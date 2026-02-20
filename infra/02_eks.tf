module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 20.0"

  cluster_name    = "mi-cluster-eks"
  cluster_version = "1.31" # Versión de Kubernetes

  vpc_id     = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnets

  # Acceso público al endpoint del cluster (para facilitar el uso de kubectl)
  cluster_endpoint_public_access = true

  # Configuración de los nodos (Node Group)
  eks_managed_node_groups = {
    nodos_trabajadores = {
      instance_types = ["t3.small"]

      min_size     = 1
      max_size     = 3
      desired_size = 2 # Aquí defines tus 2 nodos iniciales
    }
  }

  # Configuración para que el usuario que ejecuta Terraform tenga acceso admin al cluster
  enable_cluster_creator_admin_permissions = true
}