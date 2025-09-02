import subprocess

def terraformInt(command):
  process =   subprocess.run(command,shell=True,check=True,stdout=subprocess.PIPE)
  return process.stdout.decode()


# directory = where your terraform exist
# command = f"terraform -chdir={directory} init"
# command = f"terraform -chdir={directory} validate"
# command = f"terraform -chdir={directory} plan"
# command = f"terraform -chdir={directory} appy -auto-approve"
# terraformInt(command)