import subprocess

check = subprocess.run(['checkupdates'], capture_output=True, text=True)
subprocess.run(['sudo', 'pacman', '-Syu'])
core = subprocess.run(['pacman', '-Sl', 'core'], capture_output=True, text=True)
core_names = set()
system_packages = []
for line in core.stdout.splitlines():
    core_names.add(line.split()[1])
    name = line.split()[0]
    if name in core_names:
        system_packages.append(name)
        if system_pacages:
            subprocess.run(['sudo', 'pacman', '-S', '-y'] + system_packages)
