terraform {
  required_version = ">=0.13.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "vacation-tfstate-sofiia27"
    key            = "vacation/terraform.tfstate"
    region         = "eu-north-1"
  }
}

# Configure the AWS provider
provider "aws" {
  region     = "eu-north-1"
}

variable "image" {
  type = string   
}

resource "aws_lightsail_container_service" "app" {
  name  = "vacation"
  power = "nano"
  scale = 1
}

resource "aws_lightsail_container_service_deployment_version" "app" {
  service_name = aws_lightsail_container_service.app.name

  container {
    container_name = "vacation"
    image          = var.image
    ports = { "8000" = "HTTP" }
  }

  public_endpoint {
    container_name = "vacation"
    container_port = 8000
    health_check {
      healthy_threshold   = 2
      unhealthy_threshold = 2
      timeout_seconds     = 2
      interval_seconds    = 5
      path                = "/"
      success_codes       = "200-499"
    }
  }
}

output "url" {
  value = aws_lightsail_container_service.app.url
}