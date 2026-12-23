terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "eu-west-2"
  default_tags {
    tags = { Project = "caseflow" }
  }
}

variable "my_ip" {
  description = "Your public IP followed by /32"
  type        = string
  validation {
    condition     = can(cidrnetmask(var.my_ip)) && endswith(var.my_ip, "/32")
    error_message = "Use a single address, e.g. 203.0.113.5/32."
  }
}

variable "public_key_path" {
  type = string
}

data "aws_vpc" "default" {
  default = true
}

data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"] # Canonical
  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-amd64-server-*"]
  }
}

resource "aws_key_pair" "caseflow" {
  key_name   = "caseflow"
  public_key = file(var.public_key_path)
}

# SSH only. The app is reached through an SSH tunnel.
resource "aws_security_group" "caseflow" {
  name        = "caseflow"
  description = "Caseflow SSH access"
  vpc_id      = data.aws_vpc.default.id

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.my_ip]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "caseflow" {
  ami                    = data.aws_ami.ubuntu.id
  instance_type          = "t3.small"
  key_name               = aws_key_pair.caseflow.key_name
  vpc_security_group_ids = [aws_security_group.caseflow.id]
  user_data              = replace(file("${path.module}/user_data.sh"), "\r\n", "\n")

  credit_specification {
    cpu_credits = "standard" # no surplus CPU charges
  }

  metadata_options {
    http_tokens = "required"
  }

  root_block_device {
    volume_size = 30
    volume_type = "gp3"
    encrypted   = true
  }

  tags = { Name = "caseflow" }
}

output "public_ip" {
  value = aws_instance.caseflow.public_ip
}
