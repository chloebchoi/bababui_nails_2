provider "aws" {
  region = "us-east-2"
}

data "aws_ami" "ubuntu" {
  most_recent = true

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-resolute-26.04-amd64-server-*"]
  }

  owners = ["099720109477"] # Canonical
}

resource "aws_instance" "app_server" {
  ami           = data.aws_ami.ubuntu.id
  instance_type = var.instance_type
  key_name      = var.key_name        

  vpc_security_group_ids = ["sg-0b84b7154dc0768af"]   

  root_block_device {
    volume_size = 20                  
  }

  tags = {
    Name = var.instance_name
  }
}

resource "aws_ec2_instance_state" "app_server_state" {
  instance_id = aws_instance.app_server.id
  state       = "running"
}

resource "aws_eip" "web_eip" {
  domain = "vpc"
}

resource "aws_eip_association" "eip_assoc" {
  instance_id   = aws_instance.app_server.id
  allocation_id = aws_eip.web_eip.id
}
