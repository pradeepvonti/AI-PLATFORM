resource "aws_rds_cluster" "this" {
  cluster_identifier = "ai-platform-pg"
  engine             = "aurora-postgresql"
  engine_mode        = "provisioned"
  database_name      = var.db_name
  master_username    = "app_admin"
  master_password    = "ChangeMe123!"
  skip_final_snapshot = true
}

output "endpoint" {
  value = aws_rds_cluster.this.endpoint
}
