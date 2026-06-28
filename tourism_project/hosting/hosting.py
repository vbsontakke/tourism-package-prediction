from huggingface_hub import HfApi
import os
from google.colab import userdata

# Setting and retrirving token from local OS env is not working for me even
# Note: in the GitHub pipeline, it will always use HF_TOKEN from os env
token = userdata.get("HF_TOKEN")
api = HfApi(token=token)

api.upload_folder(
    folder_path="tourism_project/deployment",     # the local folder containing your files
    repo_id="vbsontakke/tourism-prediction",      # the target repo
    repo_type="space",                      # dataset, model, or space
    path_in_repo="",                     # optional: subfolder path inside the repo
)
