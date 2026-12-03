import docker
import constants

from docker.types import Mount

client = docker.from_env()
tool_mount = Mount(target="/home/builder/tools", source=constants.TOOL_REPOSITORY, type='bind')


def run_auracle_clone(target, image=constants.BASE_IMAGE):
    command = f"sh -c 'cd tools && auracle clone {target}'"
    return run_in_docker(command, image)

def run_clone(target, image=constants.BASE_IMAGE):
    command = f"sh -c 'cd tools/{target} && makepkg -s --noconfirm --nobuild'"
    return run_in_docker(command, image)

def run_in_docker(command, image):
        h = client.containers.run(image, command, mounts=[tool_mount])
        return h 
