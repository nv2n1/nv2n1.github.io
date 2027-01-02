---
title: "distrobox(1)"
name: "distrobox"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox/"
description: "distrobox-assemble takes care of creating or destroying containers in batches, based on a manifest file."
---

<dl> 
 
<dd> <pre>distrobox assemble
distrobox-assemble
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-assemble takes care of creating or destroying containers in batches, based on a manifest file. The manifest file by default is ./distrobox.ini, but can be specified using the --file flag.</p> <h2>SYNOPSIS</h2>
<p>distrobox assemble</p><dl> 
 
<dd> <pre>--file:         path or URL to the distrobox manifest/ini file
--name/-n:      run against a single entry in the manifest/ini file
--replace/-R:       replace already existing distroboxes with matching names
--dry-run/-d:       only print the container manager command generated
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<p>This is an example manifest file to create two containers:</p>
<dl> 
 
<dd> <pre>[ubuntu]
additional_packages=&quot;git vim tmux nodejs&quot;
image=ubuntu:latest
init=false
nvidia=false
pull=true
root=false
replace=true
start_now=false
# You can add comments using this #
[arch] # also inline comments are supported
additional_packages=&quot;git vim tmux nodejs&quot;
home=/tmp/home
image=archlinux:latest
init=false
start_now=true
init_hooks=&quot;touch /init-normal&quot;
nvidia=true
pre_init_hooks=&quot;touch /pre-init&quot;
pull=true
root=false
replace=false
volume=&quot;/tmp/test:/run/a /tmp/test:/run/b&quot;
    </pre> </dd>
</dl>
<p><b>Create</b></p>
<p>We can bring them up simply using</p>
<dl> 
 
<dd> <pre>distrobox assemble create
    </pre> </dd>
</dl>
<p>If the file is called distrobox.ini and is in the same directory you’re launching the command, no further arguments are needed. You can specify a custom path for the file using</p>
<dl> 
 
<dd> <pre>distrobox assemble create --file /my/custom/path.ini
    </pre> </dd>
</dl>
<p>Or even specify a remote file, by using an URL:</p>
<dl> 
 
<dd> <pre>distrobox-assemble create --file https://raw.githubusercontent.com/89luca89/dotfiles/master/distrobox.ini
    </pre> </dd>
</dl>
<p><b>Replace</b></p>
<p>By default, distrobox assemble will replace a container only if replace=true is specified in the manifest file.</p>
<p>In the example of the manifest above, the ubuntu container will always be replaced when running distrobox assemble create, while the arch container will not.</p>
<p>To force a replace for all containers in a manifest use the --replace flag</p>
<dl> 
 
<dd> <pre>distrobox assemble create --replace [--file my/custom/path.ini]
    </pre> </dd>
</dl>
<p><b>Remove</b></p>
<p>We can bring down all the containers in a manifest file by simply doing</p>
<dl> 
 
<dd> <pre>distrobox assemble rm
    </pre> </dd>
</dl>
<p>Or using a custom path for the ini file</p>
<dl> 
 
<dd> <pre>distrobox assemble rm --file my/custom/path.ini
    </pre> </dd>
</dl>
<p><b>Test</b></p>
<p>You can always test what distrobox <b>would do</b> by using the --dry-run flag. This command will only print what commands distrobox would do without actually running them.</p>
<p><b>Clone</b></p>
<p><b>Disclaimer</b>: You need to start the container once to ensure it is fully initialized and created before cloning it. The container being copied must also be stopped before the cloning process can proceed.</p>
<p><b>Available options</b></p>
<p>This is a list of available options with the corresponding type:</p>
<p>Types legend:</p>
<dl> 
<dt>•</dt> 
<dd>bool: true or false</dd> 
<dt>•</dt> 
<dd>string: a single string, for example home=&quot;/home/luca-linux/dbox&quot;</dd> 
<dt>•</dt> 
<dd>string_list: multiple strings, for example additional_packages=&quot;htop vim git&quot;. Note that string_list can be declared multiple times to be compounded:</dd>
<dd> <pre><b>[ubuntu]</b>
image=ubuntu:latest
additional_packages=&quot;git vim tmux nodejs&quot;
additional_packages=&quot;htop iftop iotop&quot;
additional_packages=&quot;zsh fish&quot;
    </pre> </dd></dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Flag Name</td> <td>Type</td> <td></td> </tr> <tr> <td>additional_flags</td> <td>string_list</td> <td>Additional flags to pass to the container manager</td> </tr> <tr> <td>additional_packages</td> <td>string_list</td> <td>Additional packages to install inside the container</td> </tr> <tr> <td>home</td> <td>string</td> <td>Which home directory should the container use</td> </tr> <tr> <td>hostname</td> <td>string</td> <td>Set hostname of the container</td> </tr> <tr> <td>image</td> <td>string</td> <td>Which image should the container use, look here for a list</td> </tr> <tr> <td>clone</td> <td>string</td> <td>Name of the Distrobox container to use as the base for a new container (the container must be stopped).</td> </tr> <tr> <td>include</td> <td>string</td> <td>Name of the entry in the manifest to include in the current definition.</td> </tr> <tr> <td>init_hooks</td> <td>string_list</td> <td>Commands to run inside the container, after the packages setup</td> </tr> <tr> <td>pre_init_hooks</td> <td>string_list</td> <td>Commands to run inside the container, before the packages setup</td> </tr> <tr> <td>volume</td> <td>string_list</td> <td>Additional volumes to mount inside the containers</td> </tr> <tr> <td>exported_apps</td> <td>string_list</td> <td>App names or desktopfile paths to export</td> </tr> <tr> <td>exported_bins</td> <td>string_list</td> <td>Binaries to export</td> </tr> <tr> <td>exported_bins_path</td> <td>string</td> <td>Optional path where to export binaries (default: $HOME/.local/bin)</td> </tr> <tr> <td>entry</td> <td>bool</td> <td>Generate an entry for the container in the app list (default: false)</td> </tr> <tr> <td>start_now</td> <td>bool</td> <td>Start the container immediately (default: false)</td> </tr> <tr> <td>init</td> <td>bool</td> <td>Specify if this is an initful container (default: false)</td> </tr> <tr> <td>nvidia</td> <td>bool</td> <td>Specify if you want to enable NVidia drivers integration (default: false)</td> </tr> <tr> <td>pull</td> <td>bool</td> <td>Specify if you want to pull the image every time (default: false)</td> </tr> <tr> <td>root</td> <td>bool</td> <td>Specify if the container is rootful (default: false)</td> </tr> <tr> <td>unshare_groups</td> <td>bool</td> <td>Specify if the container should unshare users additional groups (default: false)</td> </tr> <tr> <td>unshare_ipc</td> <td>bool</td> <td>Specify if the container should unshare the ipc namespace (default: false)</td> </tr> <tr> <td>unshare_netns</td> <td>bool</td> <td>Specify if the container should unshare the network namespace (default: false)</td> </tr> <tr> <td>unshare_process</td> <td>bool</td> <td>Specify if the container should unshare the process (pid) namespace (default: false)</td> </tr> <tr> <td>unshare_devsys</td> <td>bool</td> <td>Specify if the container should unshare /dev (default: false)</td> </tr> <tr> <td>unshare_all</td> <td>bool</td> <td>Specify if the container should unshare all the previous options (default: false)</td> </tr>
</table>
<p>The include option copies the attributes of a definition into another one. Recursive inclusions are allowed. It operates on the manifest file and the consequent distrobox containers have no relation of any kind. Please be aware that attributes in the including definition will not override nor shadow the ones in the included definition, they will simply duplicate.</p>
<p>For further explanation of each of the other options in the list, take a look at the distrobox create usage, each option corresponds to one of the create flags.</p>
<p><b>Advanced example</b></p>
<dl> 
 
<dd> <pre>[tumbleweed_distrobox]
image=registry.opensuse.org/opensuse/distrobox
pull=true
additional_packages=&quot;acpi bash-completion findutils iproute iputils sensors inotify-tools unzip&quot;
additional_packages=&quot;net-tools nmap openssl procps psmisc rsync man tig tmux tree vim htop xclip yt-dlp&quot;
additional_packages=&quot;git git-credential-libsecret&quot;
additional_packages=&quot;patterns-devel-base-devel_basis&quot;
additional_packages=&quot;ShellCheck ansible-lint clang clang-tools codespell ctags desktop-file-utils gcc golang jq python3&quot;
additional_packages=&quot;python3-bashate python3-flake8 python3-mypy python3-pipx python3-pycodestyle python3-pyflakes python3-pylint python3-python-lsp-server python3-rstcheck python3-yapf python3-yamllint rustup shfmt&quot;
additional_packages=&quot;kubernetes-client helm&quot;
init_hooks=GOPATH=&quot;${HOME}/.local/share/system-go&quot; GOBIN=/usr/local/bin go install github.com/golangci/golangci-lint/cmd/golangci-lint@latest;
init_hooks=GOPATH=&quot;${HOME}/.local/share/system-go&quot; GOBIN=/usr/local/bin go install github.com/onsi/ginkgo/v2/ginkgo@latest;
init_hooks=GOPATH=&quot;${HOME}/.local/share/system-go&quot; GOBIN=/usr/local/bin go install golang.org/x/tools/cmd/goimports@latest;
init_hooks=GOPATH=&quot;${HOME}/.local/share/system-go&quot; GOBIN=/usr/local/bin go install golang.org/x/tools/gopls@latest;
init_hooks=GOPATH=&quot;${HOME}/.local/share/system-go&quot; GOBIN=/usr/local/bin go install sigs.k8s.io/kind@latest;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/conmon;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/crun;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/docker;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/docker-compose;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/flatpak;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/podman;
init_hooks=ln -sf /usr/bin/distrobox-host-exec /usr/local/bin/xdg-open;
exported_apps=&quot;htop&quot;
exported_bins=&quot;/usr/bin/htop /usr/bin/git&quot;
exported_bins_path=&quot;~/.local/bin&quot;
    </pre> </dd>
</dl>
<p><b>Clone example</b></p>
<dl> 
 
<dd> <pre>[ubuntu]
additional_packages=&quot;git vim tmux&quot;
image=ubuntu:latest
init=false
nvidia=false
pull=true
root=false
replace=true
start_now=true
[deno_ubuntu]
clone=ubuntu
init=false
nvidia=false
pull=true
root=false
replace=true
start_now=true
pre_init_hooks=curl -fsSL https://deno.land/install.sh | sh;
[bun_ubuntu]
clone=ubuntu
init=false
nvidia=false
pull=true
root=false
replace=true
start_now=true
pre_init_hooks=curl -fsSL https://bun.sh/install | bash;
    </pre> </dd>
</dl>
<p><b>Custom login shell example</b></p>
<dl> 
 
<dd> <pre>[ubuntu]
image=ubuntu:latest
pre_init_hooks=&quot;export SHELL=/bin/bash;&quot;
    </pre> </dd>
</dl>
<p><b>Include example (inherit fields from another distrobox)</b></p>
<dl> 
 
<dd> <pre>[ubuntu]
image=ubuntu:latest
additional_packages=&quot;git vim tmux nodejs&quot;
additional_packages=&quot;htop iftop iotop&quot;
additional_packages=&quot;zsh fish&quot;
[ubuntu-nvidia]
include=ubuntu
nvidia=true
    </pre> </dd>
</dl> <h2>COMPATIBILITY</h2>
<p>This project <b>does not need a dedicated image</b>. It can use any OCI images from docker-hub, quay.io, or any registry of your choice.</p>
<p>Many cloud images are stripped down on purpose to save size and may not include commands such as which, mount, less or vi). Additional packages can be installed once inside the container. We recommend using your preferred automation tool inside the container if you find yourself having to repeatedly create new containers. Maintaining your own custom image is also an option.</p>
<p>The main concern is having basic Linux utilities (mount), basic user management utilities (usermod, passwd), and sudo correctly set.</p> <h3>SUPPORTED CONTAINER MANAGERS</h3>
<p>distrobox can run on either podman, docker or <a href="https://github.com/89luca89/lilipod">lilipod</a></p>
<p>It depends either on podman configured in rootless mode or on docker configured without sudo (follow <a href="https://docs.docker.com/engine/install/linux-postinstall/">THESE instructions</a>)</p>
<dl> 
<dt>•</dt> 
<dd>Minimum podman version: <b>2.1.0</b></dd> 
<dt>•</dt> 
<dd>Minimum docker client version: <b>19.03.15</b></dd> 
<dt>•</dt> 
<dd>Minimum lilipod version: <b>v0.0.1</b></dd>
</dl>
<p>Follow the official installation guide here:</p>
<dl> 
<dt>•</dt> 
<dd><a href="https://podman.io/getting-started/installation">https://podman.io/getting-started/installation</a></dd> 
<dt>•</dt> 
<dd><a href="https://docs.docker.com/engine/install">https://docs.docker.com/engine/install</a></dd> 
<dt>•</dt> 
<dd><a href="https://docs.docker.com/engine/install/linux-postinstall/">https://docs.docker.com/engine/install/linux-postinstall/</a></dd>
</dl> <h3>CONTAINERS DISTROS</h3>
<p>Distrobox guests tested successfully with the following container images:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Distro</td> <td>Version</td> <td>Images</td> </tr> <tr> <td>AlmaLinux (Toolbox)</td> <td>8 9</td> <td>quay.io/toolbx-images/almalinux-toolbox:8 quay.io/toolbx-images/almalinux-toolbox:9 quay.io/toolbx-images/almalinux-toolbox:latest</td> </tr> <tr> <td>Alpine (Toolbox)</td> <td>3.20 3.21 3.22 edge</td> <td>quay.io/toolbx-images/alpine-toolbox:3.20 quay.io/toolbx-images/alpine-toolbox:3.21 quay.io/toolbx-images/alpine-toolbox:3.22 quay.io/toolbx-images/alpine-toolbox:edge quay.io/toolbx-images/alpine-toolbox:latest</td> </tr> <tr> <td>AmazonLinux (Toolbox)</td> <td>2 2022</td> <td>quay.io/toolbx-images/amazonlinux-toolbox:2 quay.io/toolbx-images/amazonlinux-toolbox:2023 quay.io/toolbx-images/amazonlinux-toolbox:latest</td> </tr> <tr> <td>Archlinux (Toolbox)</td> <td></td> <td>quay.io/toolbx/arch-toolbox:latest</td> </tr> <tr> <td>ALT Linux</td> <td>p10 p11 sisyphus</td> <td>docker.io/library/alt:p10 docker.io/library/alt:p11 docker.io/library/alt:sisyphus</td> </tr> <tr> <td>Bazzite Arch</td> <td></td> <td>ghcr.io/ublue-os/bazzite-arch:latest ghcr.io/ublue-os/bazzite-arch-gnome:latest</td> </tr> <tr> <td>Centos (Toolbox)</td> <td>stream9 stream10</td> <td>quay.io/toolbx-images/centos-toolbox:stream9 quay.io/toolbx-images/centos-toolbox:stream10 quay.io/toolbx-images/centos-toolbox:latest</td> </tr> <tr> <td>Debian (Toolbox)</td> <td>11 12 13 testing unstable</td> <td>quay.io/toolbx-images/debian-toolbox:11 quay.io/toolbx-images/debian-toolbox:12 quay.io/toolbx-images/debian-toolbox:13 quay.io/toolbx-images/debian-toolbox:testing quay.io/toolbx-images/debian-toolbox:unstable quay.io/toolbx-images/debian-toolbox:latest</td> </tr> <tr> <td>Fedora (Toolbox)</td> <td>38 39 40 41 42 43 Rawhide</td> <td>registry.fedoraproject.org/fedora-toolbox:38 registry.fedoraproject.org/fedora-toolbox:39 registry.fedoraproject.org/fedora-toolbox:40 quay.io/fedora/fedora-toolbox:41 quay.io/fedora/fedora-toolbox:42 quay.io/fedora/fedora-toolbox:43 quay.io/fedora/fedora-toolbox:rawhide</td> </tr> <tr> <td>openSUSE (Toolbox)</td> <td></td> <td>registry.opensuse.org/opensuse/distrobox:latest</td> </tr> <tr> <td>RedHat (Toolbox)</td> <td>8 9</td> <td>registry.access.redhat.com/ubi8/toolbox registry.access.redhat.com/ubi9/toolbox</td> </tr> <tr> <td>Rocky Linux (Toolbox)</td> <td>8 9</td> <td>quay.io/toolbx-images/rockylinux-toolbox:8 quay.io/toolbx-images/rockylinux-toolbox:9 quay.io/toolbx-images/rockylinux-toolbox:latest</td> </tr> <tr> <td>Ubuntu (Toolbox)</td> <td>16.04 18.04 20.04 22.04 24.04</td> <td>quay.io/toolbx/ubuntu-toolbox:16.04 quay.io/toolbx/ubuntu-toolbox:18.04 quay.io/toolbx/ubuntu-toolbox:20.04 quay.io/toolbx/ubuntu-toolbox:22.04 quay.io/toolbx/ubuntu-toolbox:24.04 quay.io/toolbx/ubuntu-toolbox:latest</td> </tr> <tr> <td>Chainguard Wolfi (Toolbox)</td> <td></td> <td>quay.io/toolbx-images/wolfi-toolbox:latest</td> </tr> <tr> <td>Ublue</td> <td>ubuntu-toolbox fedora-toolbox wolfi-toolbox archlinux-distrobox</td> <td>ghcr.io/ublue-os/ubuntu-toolbox ghcr.io/ublue-os/fedora-toolbox ghcr.io/ublue-os/wolfi-toolbox ghcr.io/ublue-os/arch-toolbox</td> </tr> <tr> <td></td> <td></td> <td></td> </tr> <tr> <td>AlmaLinux</td> <td>8 8-minimal 9 9-minimal</td> <td>docker.io/library/almalinux:8 docker.io/library/almalinux:9</td> </tr> <tr> <td>Alpine Linux</td> <td>3.20 3.21 3.22 edge</td> <td>docker.io/library/alpine:3.20 docker.io/library/alpine:3.21 docker.io/library/alpine:3.22 docker.io/library/alpine:edge docker.io/library/alpine:latest</td> </tr> <tr> <td>AmazonLinux</td> <td>1 2 2023</td> <td>public.ecr.aws/amazonlinux/amazonlinux:1 public.ecr.aws/amazonlinux/amazonlinux:2 public.ecr.aws/amazonlinux/amazonlinux:2023</td> </tr> <tr> <td>Archlinux</td> <td></td> <td>docker.io/library/archlinux:latest</td> </tr> <tr> <td>Blackarch</td> <td></td> <td>docker.io/blackarchlinux/blackarch:latest</td> </tr> <tr> <td>CentOS Stream</td> <td>8 9 10</td> <td>quay.io/centos/centos:stream8 quay.io/centos/centos:stream9 quay.io/centos/centos:stream10</td> </tr> <tr> <td>Chainguard Wolfi</td> <td></td> <td>cgr.dev/chainguard/wolfi-base:latest</td> </tr> <tr> <td>Chimera Linux</td> <td></td> <td>docker.io/chimeralinux/chimera:latest</td> </tr> <tr> <td>Crystal Linux</td> <td></td> <td>registry.gitlab.com/crystal-linux/misc/docker:latest</td> </tr> <tr> <td>Debian</td> <td>7 8 9 10 11 12 13</td> <td>docker.io/debian/eol:wheezy docker.io/debian/eol:buster docker.io/debian/eol:bullseye docker.io/library/debian:bookworm-backports docker.io/library/debian:stable-backports</td> </tr> <tr> <td>Debian</td> <td>Testing</td> <td>docker.io/library/debian:testing docker.io/library/debian:testing-backports</td> </tr> <tr> <td>Debian</td> <td>Unstable</td> <td>docker.io/library/debian:unstable</td> </tr> <tr> <td>deepin</td> <td>20 (apricot) 23 (beige)</td> <td>docker.io/linuxdeepin/apricot docker.io/linuxdeepin/deepin:beige</td> </tr> <tr> <td>Fedora</td> <td>38 39 40 41 42 43 Rawhide</td> <td>quay.io/fedora/fedora:38 quay.io/fedora/fedora:39 quay.io/fedora/fedora:40 quay.io/fedora/fedora:41 quay.io/fedora/fedora:42 quay.io/fedora/fedora:43 quay.io/fedora/fedora:rawhide</td> </tr> <tr> <td>Gentoo Linux</td> <td>rolling</td> <td>docker.io/gentoo/stage3:latest</td> </tr> <tr> <td>KDE neon</td> <td>Latest</td> <td>invent-registry.kde.org/neon/docker-images/plasma:latest</td> </tr> <tr> <td>Kali Linux</td> <td>rolling</td> <td>docker.io/kalilinux/kali-rolling:latest</td> </tr> <tr> <td>Mint</td> <td>22.3</td> <td>docker.io/linuxmintd/mint22.3-amd64</td> </tr> <tr> <td>Neurodebian</td> <td>nd120</td> <td>docker.io/library/neurodebian:nd120</td> </tr> <tr> <td>openSUSE</td> <td>Leap</td> <td>registry.opensuse.org/opensuse/leap:latest</td> </tr> <tr> <td>openSUSE</td> <td>Tumbleweed</td> <td>registry.opensuse.org/opensuse/distrobox:latest registry.opensuse.org/opensuse/tumbleweed:latest registry.opensuse.org/opensuse/toolbox:latest registry.opensuse.org/opensuse/distrobox-bpftrace:latest</td> </tr> <tr> <td>Oracle Linux</td> <td>8 8-slim 9 9-slim 10 10-slim</td> <td>container-registry.oracle.com/os/oraclelinux:8 container-registry.oracle.com/os/oraclelinux:8-slim container-registry.oracle.com/os/oraclelinux:9 container-registry.oracle.com/os/oraclelinux:9-slim container-registry.oracle.com/os/oraclelinux:10 container-registry.oracle.com/os/oraclelinux:10-slim</td> </tr> <tr> <td>RedHat (UBI)</td> <td>7 8 9</td> <td>registry.access.redhat.com/ubi7/ubi registry.access.redhat.com/ubi8/ubi  registry.access.redhat.com/ubi8/ubi-init registry.access.redhat.com/ubi8/ubi-minimal registry.access.redhat.com/ubi9/ubi registry.access.redhat.com/ubi9/ubi-init registry.access.redhat.com/ubi9/ubi-minimal</td> </tr> <tr> <td>Rocky Linux</td> <td>8 8-minimal 9</td> <td>quay.io/rockylinux/rockylinux:8 quay.io/rockylinux/rockylinux:8-minimal quay.io/rockylinux/rockylinux:9 quay.io/rockylinux/rockylinux:latest</td> </tr> <tr> <td>Slackware</td> <td></td> <td>docker.io/vbatts/slackware:current</td> </tr> <tr> <td>SteamOS</td> <td></td> <td>ghcr.io/linuxserver/steamos:latest</td> </tr> <tr> <td>Ubuntu</td> <td>14.04 16.04 18.04 20.04 22.04 24.04</td> <td>docker.io/library/ubuntu:14.04 docker.io/library/ubuntu:16.04 docker.io/library/ubuntu:18.04 docker.io/library/ubuntu:20.04 docker.io/library/ubuntu:22.04 docker.io/library/ubuntu:24.04</td> </tr> <tr> <td>Vanilla OS</td> <td>VSO</td> <td>ghcr.io/vanilla-os/vso:main</td> </tr> <tr> <td>Void Linux</td> <td>glibc musl</td> <td>ghcr.io/void-linux/void-glibc-full:latest ghcr.io/void-linux/void-musl-full:latest</td> </tr>
</table>
<p>Images marked with <b>Toolbox</b> are tailored images made by the community efforts in <a href="https://github.com/toolbx-images/images">toolbx-images/images</a>, so they are more indicated for desktop use, and first setup will take less time. Note however that if you use a non-toolbox preconfigured image, the <b>first</b> distrobox-enter you’ll perform can take a while as it will download and install the missing dependencies.</p>
<p>A small time tax to pay for the ability to use any type of image. This will <b>not</b> occur after the first time, <b>subsequent</b> <b>enters will be much faster.</b></p>
<p>NixOS is not a supported container distro, and there are currently no plans to bring support to it. If you are looking for unprivileged NixOS environments, we suggest you look into <a href="https://nixos.org/manual/nix/unstable/command-ref/nix-shell.html">nix-shell</a> or <a href="https://github.com/DavHau/nix-portable">nix portable</a></p> <h3>NEW DISTRO SUPPORT</h3>
<p>If your distro of choice is not on the list, open an issue requesting support for it, we can work together to check if it is possible to add support for it.</p>
<p>Or just try using it anyway, if it works, open an issue and it will be added to the list!</p> <h3>OLDER DISTRIBUTIONS</h3>
<p>For older distributions like CentOS 5, CentOS 6, Debian 6, Ubuntu 12.04, compatibility is not assured.</p>
<p>Their libc version is incompatible with kernel releases after &gt;=4.11. A work around this is to use the vsyscall=emulate flag in the bootloader of the host.</p>
<p>Keep also in mind that mirrors could be down for such old releases, so you will need to build a custom distrobox image to ensure basic dependencies are met.</p> <h3>GPU ACCELERATION SUPPORT</h3>
<p>For Intel and AMD Gpus, the support is baked in, as the containers will install their latest available mesa/dri drivers.</p>
<p>For NVidia, you can use the --nvidia flag during create, see distrobox-create documentation to discover how to use it.</p>
<p>Alternatively, you can use the nvidia-container-toolkit utility to set up the integration independently from the distrobox’s own flag.</p> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox create
distrobox-create
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-create takes care of creating the container with input name and image. The created container will be tightly integrated with the host, allowing sharing of the HOME directory of the user, external storage, external usb devices and graphical apps (X11/Wayland), and audio.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox create</b></p>
<dl> 
 
<dd> <pre>--image/-i:     image to use for the container  default: ${container_image_default}
--name/-n:      name for the distrobox          default: ${container_name_default}
--hostname:     hostname for the distrobox      default: &lt;container-name&gt;.$(uname -n)
--pull/-p:      pull the image even if it exists locally (implies --yes)
--yes/-Y:       non-interactive, pull images without asking
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--clone/-c:     name of the distrobox container to use as base for a new container
            this will be useful to either rename an existing distrobox or have multiple copies
            of the same environment.
--home/-H:      select a custom HOME directory for the container. Useful to avoid host's home littering with temp files.
--volume:       additional volumes to add to the container
--additional-flags/-a:  additional flags to pass to the container manager command
--additional-packages/-ap:  additional packages to install during initial container setup
--init-hooks:       additional commands to execute at the end of container initialization
--pre-init-hooks:   additional commands to execute at the start of container initialization
--init/-I:      use init system (like systemd) inside the container.
            this will make host's processes not visible from within the container. (assumes --unshare-process)
            may require additional packages depending on the container image: https://github.com/89luca89/distrobox/blob/main/docs/useful_tips.md#using-init-system-inside-a-distrobox
--nvidia:       try to integrate host's nVidia drivers in the guest
--platform:     specify which platform to use, eg: linux/arm64
--unshare-devsys:          do not share host devices and sysfs dirs from host
--unshare-groups:          do not forward user's additional groups into the container
--unshare-ipc:          do not share ipc namespace with host
--unshare-netns:        do not share the net namespace with host
--unshare-process:          do not share process namespace with host
--unshare-all:          activate all the unshare flags below
--compatibility/-C: show list of compatible images
--help/-h:      show this message
--no-entry:     do not generate a container entry in the application list
--dry-run/-d:       only print the container manager command generated
--verbose/-v:       show more verbosity
--version/-V:       show version
--absolutely-disable-root-password-i-am-really-positively-sure: ⚠️ ⚠️  when setting up a rootful distrobox, this will skip user password setup, leaving it blank. ⚠️ ⚠️
    </pre> </dd>
</dl> <h2>COMPATIBILITY</h2>
<dl> 
 
<dd> <pre>for a list of compatible images and container managers, please consult the man page:
    man distrobox
    man distrobox-compatibility
or consult the documentation page on: https://github.com/89luca89/distrobox/blob/main/docs/compatibility.md#containers-distros
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a distrobox with image alpine, called my-alpine container</p>
<dl> 
 
<dd> <pre>distrobox create --image alpine my-alpine-container
    </pre> </dd>
</dl>
<p>Create a distrobox from fedora-toolbox:35 image</p>
<dl> 
 
<dd> <pre>distrobox create --image registry.fedoraproject.org/fedora-toolbox:35 --name fedora-toolbox-35
    </pre> </dd>
</dl>
<p>Clone an existing distrobox container</p>
<dl> 
 
<dd> <pre>distrobox create --clone fedora-35 --name fedora-35-copy
    </pre> </dd>
</dl>
<p>Always pull for the new image when creating a distrobox</p>
<dl> 
 
<dd> <pre>distrobox create --pull --image centos:stream9 --home ~/distrobox/centos9
    </pre> </dd>
</dl>
<p>Add additional environment variables to the container</p>
<dl> 
 
<dd> <pre>distrobox create --image fedora:35 --name test --additional-flags &quot;--env MY_VAR=value&quot;
    </pre> </dd>
</dl>
<p>Add additional volumes to the container</p>
<dl> 
 
<dd> <pre>distrobox create --image fedora:35 --name test --volume /opt/my-dir:/usr/local/my-dir:rw --additional-flags &quot;--pids-limit -1&quot;
    </pre> </dd>
</dl>
<p>Add additional packages to the container</p>
<dl> 
 
<dd> <pre>distrobox create --image alpine:latest --name test2 --additional-packages &quot;git tmux vim&quot;
    </pre> </dd>
</dl>
<p>Use init-hooks to perform an action during container startup</p>
<dl> 
 
<dd> <pre>distrobox create --image alpine:latest --name test --init-hooks &quot;touch /var/tmp/test1 &amp;&amp; touch /var/tmp/test2&quot;
    </pre> </dd>
</dl>
<p>Use pre-init-hooks to perform an action at the beginning of the container startup (before any package manager starts)</p>
<dl> 
 
<dd> <pre>distrobox create -i docker.io/almalinux/8-init --init --name test --pre-init-hooks &quot;dnf config-manager --enable powertools &amp;&amp; dnf -y install epel-release&quot;
    </pre> </dd>
</dl>
<p>Use init to create a Systemd container (acts similar to an LXC):</p>
<dl> 
 
<dd> <pre>distrobox create -i ubuntu:latest --name test --additional-packages &quot;systemd libpam-systemd pipewire-audio-client-libraries&quot; --init
    </pre> </dd>
</dl>
<p>Use init to create a OpenRC container (acts similar to an LXC):</p>
<dl> 
 
<dd> <pre>distrobox create -i alpine:latest --name test --additional-packages &quot;openrc&quot; --init
    </pre> </dd>
</dl>
<p>Use host’s NVidia drivers integration</p>
<dl> 
 
<dd> <pre>distrobox create --image ubuntu:22.04 --name ubuntu-nvidia --nvidia
    </pre> </dd>
</dl>
<p>Do not use host’s IP inside the container:</p>
<dl> 
 
<dd> <pre>distrobox create --image ubuntu:latest --name test --unshare-netns
    </pre> </dd>
</dl>
<p>Create a more isolated container, where only the $HOME, basic sockets and host’s FS (in /run/host) is shared:</p>
<dl> 
 
<dd> <pre>distrobox create --name unshared-test --unshare-all
    </pre> </dd>
</dl>
<p>Create a more isolated container, with it’s own init system, this will act very similar to a full LXC container:</p>
<dl> 
 
<dd> <pre>distrobox create --name unshared-init-test --unshare-all --init --image fedora:latest
    </pre> </dd>
</dl>
<p>Use environment variables to specify container name, image and container manager:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_NON_INTERACTIVE=1 DBX_CONTAINER_NAME=test-alpine DBX_CONTAINER_IMAGE=alpine distrobox-create
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_ALWAYS_PULL
DBX_CONTAINER_CUSTOM_HOME
DBX_CONTAINER_HOME_PREFIX
DBX_CONTAINER_IMAGE
DBX_CONTAINER_MANAGER
DBX_CONTAINER_NAME
DBX_CONTAINER_HOSTNAME
DBX_NON_INTERACTIVE
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl>
<p>DBX_CONTAINER_HOME_PREFIX defines where containers’ home directories will be located. If you define it as ~/dbx then all future containers’ home directories will be ~/dbx/$container_name</p> <h2>EXTRA</h2>
<p>The --additional-flags or -a is useful to modify defaults in the container creations. For example:</p>
<dl> 
 
<dd> <pre>distrobox create -i docker.io/library/archlinux -n dev-arch
podman container inspect dev-arch | jq '.[0].HostConfig.PidsLimit'
2048
distrobox rm -f dev-arch
distrobox create -i docker.io/library/archlinux -n dev-arch --volume $CBL_TC:/tc --additional-flags &quot;--pids-limit -1&quot;
podman container inspect dev-arch | jq '.[0].HostConfig,.PidsLimit'
0
    </pre> </dd>
</dl>
<p>Additional volumes can be specified using the --volume flag. This flag follows the same standard as docker and podman to specify the mount point so --volume SOURCE_PATH:DEST_PATH:MODE.</p>
<dl> 
 
<dd> <pre>distrobox create --image docker.io/library/archlinux --name dev-arch --volume /usr/share/:/var/test:ro
    </pre> </dd>
</dl>
<p>During container creation, it is possible to specify (using the additional-flags) some environment variables that will persist in the container and be independent from your environment:</p>
<dl> 
 
<dd> <pre>distrobox create --image fedora:35 --name test --additional-flags &quot;--env MY_VAR=value&quot;
    </pre> </dd>
</dl>
<p>The --init-hooks is useful to add commands to the entrypoint (init) of the container. This could be useful to create containers with a set of programs already installed, add users, groups.</p>
<dl> 
 
<dd> <pre>distrobox create  --image fedora:35 --name test --init-hooks &quot;dnf groupinstall -y \&quot;C Development Tools and Libraries\&quot;&quot;
    </pre> </dd>
</dl>
<p>The --init is useful to create a container that will use its own separate init system within. For example using:</p>
<dl> 
 
<dd> <pre>distrobox create -i docker.io/almalinux/8-init --init --name test
distrobox create -i docker.io/library/debian --additional-packages &quot;systemd&quot; --init --name test-debian
    </pre> </dd>
</dl>
<p>Inside the container we will be able to use normal systemd units:</p>
<dl> 
 
<dd> <pre>~$ distrobox enter test
user@test:~$ sudo systemctl enable --now sshd
user@test:~$ sudo systemctl status sshd
    ● sshd.service - OpenSSH server daemon
       Loaded: loaded (/usr/lib/systemd/system/sshd.service; enabled; vendor preset: enabled)
       Active: active (running) since Fri 2022-01-28 22:54:50 CET; 17s ago
         Docs: man:sshd(8)
               man:sshd_config(5)
     Main PID: 291 (sshd)
    </pre> </dd>
</dl>
<p>Note that enabling --init <b>will disable host’s</b> <b>process integration</b>. From within the container you will not be able to see and manage host’s processes. This is needed because /sbin/init must be pid 1.</p>
<p>If you want to use a non-pre-create image, you’ll need to add the additional package:</p>
<dl> 
 
<dd> <pre>distrobox create -i alpine:latest --init --additional-packages &quot;openrc&quot; -n test
distrobox create -i debian:stable --init --additional-packages &quot;systemd libpam-systemd pipewire-audio-client-libraries&quot; -n test
distrobox create -i ubuntu:22.04 --init --additional-packages &quot;systemd libpam-systemd pipewire-audio-client-libraries&quot; -n test
distrobox create -i archlinux:latest --init --additional-packages &quot;systemd&quot; -n test
distrobox create -i registry.opensuse.org/opensuse/tumbleweed:latest --init --additional-packages &quot;systemd&quot; -n test
distrobox create -i registry.fedoraproject.org/fedora:39 --init --additional-packages &quot;systemd&quot; -n test
    </pre> </dd>
</dl>
<p>The --init flag is useful to create system containers, where the container acts more similar to a full VM than an application-container. Inside you’ll have a separate init, user-session, daemons and so on.</p>
<p>The --home flag let’s you specify a custom HOME for the container. Note that this will NOT prevent the mount of the host’s home directory, but will ensure that configs and dotfiles will not litter it.</p>
<p>The --root flag will let you create a container with real root privileges. At first enter the user will be required to setup a password. This is done in order to not enable passwordless sudo/su, in a <b>rootful</b> container, this is needed because <b>in this mode,</b> <b>root inside the container is also root outside the container!</b></p>
<p>The --absolutely-disable-root-password-i-am-really-positively-sure will skip user password setup, leaving it blank. <b>This is genuinely dangerous and you really, positively should NOT</b> <b>enable this</b>.</p>
<p>From version 1.4.0 of distrobox, when you create a new container, it will also generate an entry in the applications list.</p> <h3>NVidia integration</h3>
<p>If your host has an NVidia gpu, with installed proprietary drivers, you can integrate them with the guests by using the --nvidia flag:</p>
<p>distrobox create --nvidia --image ubuntu:latest --name ubuntu-nvidia</p>
<p>Be aware that <b>this is not compatible with non-glibc systems</b> and <b>needs somewhat newer distributions to work</b>.</p>
<p>This feature was tested working on:</p>
<dl> 
<dt>•</dt> 
<dd>Almalinux</dd> 
<dt>•</dt> 
<dd>Archlinux</dd> 
<dt>•</dt> 
<dd>Centos 7 and newer</dd> 
<dt>•</dt> 
<dd>Clearlinux</dd> 
<dt>•</dt> 
<dd>Debian 10 and newer</dd> 
<dt>•</dt> 
<dd>OpenSUSE Leap</dd> 
<dt>•</dt> 
<dd>OpenSUSE Tumbleweed</dd> 
<dt>•</dt> 
<dd>Rockylinux</dd> 
<dt>•</dt> 
<dd>Ubuntu 18.04 and newer</dd> 
<dt>•</dt> 
<dd>Void Linux (glibc)</dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox enter
distrobox-enter
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-enter takes care of entering the container with the name specified. Default command executed is your SHELL, but you can specify different shells or entire commands to execute. If using it inside a script, an application, or a service, you can specify the –headless mode to disable tty and interactivity.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox enter</b></p>
<dl> 
 
<dd> <pre>--name/-n:      name for the distrobox                      default: my-distrobox
--/-e:          end arguments execute the rest as command to execute at login   default: default ${USER}'s shell
--no-tty/-T:        do not instantiate a tty
--no-workdir/-nw:   always start the container from container's home directory
--additional-flags/-a:  additional flags to pass to the container manager command
--help/-h:      show this message
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--dry-run/-d:       only print the container manager command generated
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Enter a distrobox named “example”</p>
<dl> 
 
<dd> <pre>distrobox-enter example
    </pre> </dd>
</dl>
<p>Enter a distrobox specifying a command</p>
<dl> 
 
<dd> <pre>distrobox-enter --name fedora-toolbox-35 -- bash -l
distrobox-enter my-alpine-container -- sh -l
    </pre> </dd>
</dl>
<p>Use additional podman/docker/lilipod flags while entering a distrobox</p>
<dl> 
 
<dd> <pre>distrobox-enter --additional-flags &quot;--preserve-fds&quot; --name test -- bash -l
    </pre> </dd>
</dl>
<p>Specify additional environment variables while entering a distrobox</p>
<dl> 
 
<dd> <pre>distrobox-enter --additional-flags &quot;--env MY_VAR=value&quot; --name test -- bash -l
MY_VAR=value distrobox-enter --additional-flags &quot;--preserve-fds&quot; --name test -- bash -l
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager and container name:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_CONTAINER_NAME=test-alpine distrobox-enter
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_NAME
DBX_CONTAINER_MANAGER
DBX_SKIP_WORKDIR
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl> <h2>EXTRA</h2>
<p>This command is used to enter the distrobox itself. Personally, I just create multiple profiles in my gnome-terminal to have multiple distros accessible.</p>
<p>The --additional-flags or -a is useful to modify default command when executing in the container. For example:</p>
<dl> 
 
<dd> <pre>distrobox enter -n dev-arch --additional-flags &quot;--env my_var=test&quot; -- printenv &amp;| grep my_var
my_var=test
    </pre> </dd>
</dl>
<p>This is possible also using normal env variables:</p>
<dl> 
 
<dd> <pre>my_var=test distrobox enter -n dev-arch --additional-flags -- printenv &amp;| grep my_var
my_var=test
    </pre> </dd>
</dl>
<p>If you’d like to enter a rootful container having distrobox use a program other than `sudo' to run podman/docker/lilipod as root, such as `pkexec' or `doas', you may specify it with the DBX_SUDO_PROGRAM environment variable. For example, to use `doas' to enter a rootful container:</p>
<dl> 
 
<dd> <pre>DBX_SUDO_PROGRAM=&quot;doas&quot; distrobox enter -n container --root
    </pre> </dd>
</dl>
<p>Additionally, in one of the config file paths that distrobox supports, such as ~/.distroboxrc, you can also append the line distrobox_sudo_program=&quot;doas&quot; (for example) to always run distrobox commands involving rootful containers using `doas'.</p> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox ephemeral
distrobox-ephemeral
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-ephemeral creates a temporary distrobox that is automatically destroyed when the command is terminated.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox ephemeral</b></p>
<dl> 
 
<dd> <pre>--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--help/-h:      show this message
--/-e:          end arguments execute the rest as command to execute at login   default: default ${USER}'s shell
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-ephemeral --image alpine:latest -- cat /etc/os-release
distrobox-ephemeral --root --verbose --image alpine:latest --volume /opt:/opt
    </pre> </dd>
</dl>
<p>You can also use flags from <b>distrobox-create</b> to customize the ephemeral container to run.</p> <h2>SEE ALSO</h2>
<dl> 
 
<dd> <pre>distrobox-create --help
man distrobox-create
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>distrobox-ephemeral calls distrobox-create, SEE ALSO distrobox-create(1) for
a list of supported environment variables to use.
    </pre> </dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox-export
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Application and binary exporting</b></p>
<p>distrobox-export takes care of exporting an app or a binary from the container to the host.</p>
<p>The exported app will be easily available in your normal launcher and it will automatically be launched from the container it is exported from.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox-export</b></p>
<dl> 
 
<dd> <pre>--app/-a:       name of the application to export or absolute path to desktopfile to export
--bin/-b:       absolute path of the binary to export
--list-apps:        list applications exported from this container
--list-binaries     list binaries exported from this container, use -ep to specify custom paths to search
--delete/-d:        delete exported application or binary
--export-label/-el: label to add to exported application name.
            Use &quot;none&quot; to disable.
            Defaults to (on \$container_name)
--export-path/-ep:  path where to export the binary
--extra-flags/-ef:  extra flags to add to the command
--enter-flags/-nf:  flags to add to distrobox-enter
--sudo/-S:      specify if the exported item should be run as sudo
--help/-h:      show this message
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl>
<p>You may want to install graphical applications or CLI tools in your distrobox. Using distrobox-export from <b>inside</b> the container will let you use them from the host itself.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-export --app mpv [--extra-flags &quot;flags&quot;] [--delete] [--sudo]
distrobox-export --bin /path/to/bin [--export-path ~/.local/bin] [--extra-flags &quot;flags&quot;] [--delete] [--sudo]
    </pre> </dd>
</dl>
<p><b>App export example</b></p>
<dl> 
 
<dd> <pre>distrobox-export --app abiword
    </pre> </dd>
</dl>
<p>This tool will simply copy the original .desktop files along with needed icons, add the prefix /usr/local/bin/distrobox-enter -n distrobox_name -e ... to the commands to run, and save them in your home to be used directly from the host as a normal app.</p>
<dl> 
 
<dd> <pre>distrobox-export --app /opt/application/my-app.desktop
    </pre> </dd>
</dl>
<p>This will skip searching for the desktopfile in canonical paths, and just use the provided file path.</p>
<p><b>Binary export example</b></p>
<dl> 
 
<dd> <pre>distrobox-export --bin /usr/bin/code --extra-flags &quot;--foreground&quot; --export-path $HOME/.local/bin
    </pre> </dd>
</dl>
<p>In the case of exporting binaries, you will have to specify <b>where</b> to export it (--export-path) and the tool will create a little wrapper script that will distrobox-enter -e from the host, the desired binary. This can be handy with the use of direnv to have different versions of the same binary based on your env or project.</p>
<p>The exported binaries will be exported in the “–export-path” of choice as a wrapper script that acts naturally both on the host and in the container.</p>
<p><b>Additional flags</b></p>
<p>You can specify additional flags to add to the command, for example if you want to export an electron app, you could add the “–foreground” flag to the command:</p>
<dl> 
 
<dd> <pre>distrobox-export --app atom --extra-flags &quot;--foreground&quot;
distrobox-export --bin /usr/bin/vim --export-path ~/.local/bin --extra-flags &quot;-p&quot;
    </pre> </dd>
</dl>
<p>This works for binaries and apps. Extra flags are only used then the exported app or binary is used from the host, using them inside the container will not include them.</p>
<p><b>Unexport</b></p>
<p>The option “–delete” will un-export an app or binary</p>
<dl> 
 
<dd> <pre>distrobox-export --app atom --delete
distrobox-export --bin /usr/bin/vim --export-path ~/.local/bin --delete
    </pre> </dd>
</dl>
<p><b>Run as root in the container</b></p>
<p>The option “–sudo” will launch the exported item as root inside the distrobox.</p>
<p><b>Notes</b></p>
<p>Note you can use –app OR –bin but not together. [IMAGE: <a href="https://user-images.githubusercontent.com/598882/144294795-c7785620-bf68-4d1b-b251-1e1f0a32a08d.png">app-export</a>] app-export</p>
<p>NOTE: some electron apps such as vscode and atom need additional flags to work from inside the container, use the --extra-flags option to provide a series of flags, for example:</p>
<p>distrobox-export --app atom --extra-flags &quot;--foreground&quot;</p> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox generate-entry
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-generate-entry will create a desktop icon for one of the available distroboxes. This will be then deleted when you remove the matching distrobox.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox generate-entry</b></p>
<dl> 
 
<dd> <pre>--help/-h:      show this message
--all/-a:       perform for all distroboxes
--delete/-d:        delete the entry
--icon/-i:      specify a custom icon [/path/to/icon] (default auto)
--root/-r:      perform on rootful distroboxes
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate an entry for a container</p>
<dl> 
 
<dd> <pre>distrobox generate-entry my-container-name
    </pre> </dd>
</dl>
<p>Specify a custom icon for the entry</p>
<dl> 
 
<dd> <pre>distrobox generate-entry my-container-name --icon /path/to/icon.png
    </pre> </dd>
</dl>
<p>Generate an entry for all distroboxes</p>
<dl> 
 
<dd> <pre>distrobox generate-entry --all
    </pre> </dd>
</dl>
<p>Delete an entry</p>
<dl> 
 
<dd> <pre>distrobox generate-entry container-name --delete
    </pre> </dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox-host-exec
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-host-exec lets one execute command on the host, while inside of a container.</p>
<p>Under the hood, distrobox-host-exec uses host-spawn a project that lets us execute commands back on the host. If the tool is not found the user will be prompted to install it.</p> <h2>SYNOPSIS</h2>
<p>Just pass to “distrobox-host-exec” any command and all its arguments, if any.</p>
<dl> 
 
<dd> <pre>--help/-h:      show this message
--verbose/-v:       show more verbosity
--version/-V:       show version
--yes/-Y:       Automatically answer yes to prompt:
                            host-spawn will be installed on the guest system
                            if host-spawn is not detected.
                            This behaviour is default when running in a non-interactive shell.
    </pre> </dd>
</dl>
<p>If no command is provided, it will execute “$SHELL”.</p>
<p>Alternatively, you can symlink a command name to distrobox-host-exec and then call that command by its name on the host, while inside of a container.</p> <h2>EXAMPLES</h2> <h3>Run individual commands</h3>
<dl> 
 
<dd> <pre>distrobox-host-exec ls
distrobox-host-exec bash -l
distrobox-host-exec flatpak run org.mozilla.firefox
distrobox-host-exec podman ps -a
    </pre> </dd>
</dl> <h3>Drop into host shell</h3>
<dl> 
 
<dd> <pre>~$: distrobox-host-exec # No command, executes &quot;$SHELL&quot; on the host
~$: distrobox-host-exec # This command now runs on the host
You must run  distrobox-host-exec inside a container!
    </pre> </dd>
</dl> <h3>Symlinking host commands</h3>
<p>Use the host command name to create a symlink to distrobox-host-exec. You can then call the host command from within the container.</p>
<dl> 
 
<dd> <pre>~$: git # We do not have git in the container
bash: git: command not found
~$: sudo ln -s /usr/bin/distrobox-host-exec /usr/local/bin/git
~$: git version
git version 2.51.1
    </pre> </dd>
</dl>
<p>You can control podman on the host from within the container as follows:</p>
<dl> 
 
<dd> <pre>~$: ln -s /usr/bin/distrobox-host-exec /usr/local/bin/podman
~$: ls -l /usr/local/bin/podman
lrwxrwxrwx. 1 root root 51 Jul 11 19:26 /usr/local/bin/podman -&gt; /usr/bin/distrobox-host-exec
~$: podman version
...this is executed on host...
    </pre> </dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox-init
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Init the distrobox (not to be launched manually)</b></p>
<p>distrobox-init is the entrypoint of a created distrobox. Note that this HAS to run from inside a distrobox, will not work if you run it from your host.</p>
<p><b>This is not intended to be used manually, but instead used by</b> <b>distrobox-create to set up the container’s entrypoint.</b></p>
<p>distrobox-init will take care of installing missing dependencies (eg. sudo), set up the user and groups, mount directories from the host to ensure the tight integration.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox-init</b></p>
<dl> 
 
<dd> <pre>--name/-n:      user name
--user/-u:      uid of the user
--group/-g:     gid of the user
--home/-d:      path/to/home of the user
--help/-h:      show this message
--additional-packages:  packages to install in addition
--init/-I:      whether to use or not init
--pre-init-hooks:   commands to execute prior to init
--nvidia:       try to integrate host's nVidia drivers in the guest
--upgrade/-U:       run init in upgrade mode
--verbose/-v:       show more verbosity
--version/-V:       show version
--:         end arguments execute the rest as command to execute during init
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-init --name test-user --user 1000 --group 1000 --home /home/test-user
distrobox-init --upgrade
    </pre> </dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox list
distrobox-list
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-list lists available distroboxes. It detects them and lists them separately from the rest of normal containers.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox list</b></p>
<dl> 
 
<dd> <pre>--help/-h:      show this message
--no-color:     disable color formatting
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-list
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; distrobox-list
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER
DBX_SUDO_PROGRAM
    </pre> [IMAGE: <a href="https://user-images.githubusercontent.com/598882/147831082-24b5bc2e-b47e-49ac-9b1a-a209478c9705.png">image</a>] image</dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox rm
distrobox-rm
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-rm delete one of the available distroboxes.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox rm</b></p>
<dl> 
 
<dd> <pre>--all/-a:       delete all distroboxes
--force/-f:     force deletion
--rm-home:      remove the mounted home if it differs from the host user's one
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--help/-h:      show this message
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-rm container-name [--force] [--all]
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager and name:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_CONTAINER_NAME=test-alpine distrobox-rm
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER
DBX_CONTAINER_NAME
DBX_NON_INTERACTIVE
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox stop
distrobox-stop
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-stop stop a running distrobox.</p>
<p>Distroboxes are left running, even after exiting out of them, so that subsequent enters are really quick. This is how they can be stopped.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox stop</b></p>
<dl> 
 
<dd> <pre>--all/-a:       stop all distroboxes
--yes/-Y:       non-interactive, stop without asking
--help/-h:      show this message
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-stop container-name1 container-name2
distrobox-stop container-name
distrobox-stop --all
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager and name:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_CONTAINER_NAME=test-alpine distrobox-stop
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER
DBX_CONTAINER_NAME
DBX_NON_INTERACTIVE
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl> <h2>NAME</h2>
<dl> 
 
<dd> <pre>distrobox-upgrade
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-upgrade will enter the specified list of containers and will perform an upgrade using the container’s package manager.</p> <h2>SYNOPSIS</h2>
<p><b>distrobox upgrade</b></p>
<dl> 
 
<dd> <pre>--help/-h:      show this message
--all/-a:       perform for all distroboxes
--running:      perform only for running distroboxes
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Upgrade all distroboxes</p>
<dl> 
 
<dd> <pre>distrobox-upgrade --all
    </pre> </dd>
</dl>
<p>Upgrade all running distroboxes</p>
<dl> 
 
<dd> <pre>distrobox-upgrade --all --running
    </pre> </dd>
</dl>
<p>Upgrade a specific distrobox</p>
<dl> 
 
<dd> <pre>distrobox-upgrade alpine-linux 
    </pre> </dd>
</dl>
<p>Upgrade a list of distroboxes</p>
<dl> 
 
<dd> <pre>distrobox-upgrade alpine-linux ubuntu22 my-distrobox123
    </pre> </dd>
</dl>
<p><b>Automatically update all distro</b></p>
<p>You can create a systemd service to perform distrobox-upgrade automatically, this example shows how to run it daily:</p>
<p>~/.config/systemd/user/distrobox-upgrade.service</p>
<dl> 
 
<dd> <pre>[Unit]
Description=distrobox-upgrade Automatic Update
[Service]
Type=simple
ExecStart=distrobox-upgrade --all
StandardOutput=null
    </pre> </dd>
</dl>
<p>~/.config/systemd/user/distrobox-upgrade.timer</p>
<dl> 
 
<dd> <pre>[Unit]
Description=distrobox-upgrade Automatic Update Trigger
[Timer]
OnBootSec=1h
OnUnitInactiveSec=1d
[Install]
WantedBy=timers.target
    </pre> </dd>
</dl>
<p>Then simply do a systemctl --user daemon-reload &amp;&amp; systemctl --user enable --now distrobox-upgrade.timer</p>
