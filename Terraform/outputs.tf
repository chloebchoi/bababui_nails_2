output "server_ip" {
  description = "Elastic public IP of the server"
  value       = aws_eip.web_eip.public_ip
}
