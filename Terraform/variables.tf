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

variable "key_name" {
  description = "Name so ansible csn SSH in."
  type        = string
}
