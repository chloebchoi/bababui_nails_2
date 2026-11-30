variable "instance_name" {
  description = "Value of the EC2 instance's Name tag."
  type        = string
  default     = "519-final-terraform-server"
}

variable "instance_type" {
  description = "The EC2 instance's type."
  type        = string
  default     = "m7i-flex.large"
}

variable "image" {
  description = "Docker image to run."
  type        = string
  default     = "marcuslieu/bababui-nails:latest"
}

variable "deploy_id" {
  description = "To avoid pulling non-updated image"
  type        = string
  default     = "manual"
}

variable "env_file" {
  description = "Secret file with database keys"
  type        = string
  sensitive   = true
}
