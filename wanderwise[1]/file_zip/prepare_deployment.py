"""
Script to prepare WanderWise+ for deployment
Creates a deployment-ready package
"""
import os
import shutil
import zipfile

def create_deployment_package():
    """Create a deployment-ready package"""
    
    # Create deployment directory
    deploy_dir = "wanderwise_deploy"
    if os.path.exists(deploy_dir):
        shutil.rmtree(deploy_dir)
    os.makedirs(deploy_dir)
    
    # Essential files to include
    essential_files = [
        "app_minimal.py",
        "config.py",
        "requirements_deploy.txt",
        "DEPLOYMENT.md",
        ".env"
    ]
    
    # Essential directories
    essential_dirs = [
        "components",
        "data", 
        "utils",
        "static",
        ".streamlit"
    ]
    
    print("📦 Creating deployment package...")
    
    # Copy essential files
    for file in essential_files:
        if os.path.exists(file):
            shutil.copy2(file, deploy_dir)
            print(f"✅ Copied {file}")
        else:
            print(f"⚠️  Missing {file}")
    
    # Copy essential directories
    for dir_name in essential_dirs:
        if os.path.exists(dir_name):
            shutil.copytree(dir_name, os.path.join(deploy_dir, dir_name))
            print(f"✅ Copied {dir_name}/")
        else:
            print(f"⚠️  Missing {dir_name}/")
    
    # Create zip file
    zip_path = "wanderwise_deployment.zip"
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(deploy_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arc_path = os.path.relpath(file_path, deploy_dir)
                zipf.write(file_path, arc_path)
    
    print(f"🎉 Deployment package created: {zip_path}")
    print(f"📁 Deployment folder: {deploy_dir}")
    print("\n📋 Next steps:")
    print("1. Upload the contents of 'wanderwise_deploy' folder to GitHub")
    print("2. Deploy on Streamlit Cloud using the GitHub repository")
    print("3. Configure environment variables in deployment settings")

if __name__ == "__main__":
    create_deployment_package()
