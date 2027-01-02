---
title: "distrobox-assemble(1)"
name: "distrobox-assemble"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-assemble/"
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
</dl>
