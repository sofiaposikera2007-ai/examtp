terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

variable "dockerhub_user" {
  type = string
}

provider "docker" {
  host = "npipe:////.//pipe//docker_engine"   # Windows; на Linux/Mac цей рядок прибрати
}

resource "docker_image" "vacation" {
  name = "${var.dockerhub_user}/vacation:latest"
}

resource "docker_container" "vacation" {
  name  = "vacation"
  image = docker_image.vacation.image_id
  ports {
    internal = 8000
    external = 8000
  }
}

output "url" {
  value = "http://localhost:8000/docs"
}