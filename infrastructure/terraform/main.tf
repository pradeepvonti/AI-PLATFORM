terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

module "network" {
  source   = "./modules/network"
  vpc_cidr = var.vpc_cidr
}

module "database" {
  source            = "./modules/database"
  vpc_id            = module.network.vpc_id
  private_subnet_ids = module.network.private_subnet_ids
  db_name           = "aiplatform"
}
