resource "aws_vpc" "this" {
  cidr_block = var.vpc_cidr
}

output "vpc_id" {
  value = aws_vpc.this.id
}

output "private_subnet_ids" {
  value = []
}
