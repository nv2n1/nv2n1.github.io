---
title: "quickemu(1)"
name: "quickemu"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quickemu/"
description: "quickemu – A quick VM builder and manager"
---

<p>quickemu – A quick VM builder and manager</p> <h2>SYNOPSIS</h2>
<pre><code>quickemu [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>quickemu</b> will create and run highly optimised desktop virtual machines for Linux, macOS and Windows</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--vm</b></dt> 
<dd>vm configuration file</dd>
</dl>
<p>You can also pass optional parameters</p>
<dl> 
<dt><b>--access</b></dt> 
<dd>Enable remote spice access support. 'local' (default), 'remote', 'clientipaddress'</dd> 
<dt><b>--braille</b></dt> 
<dd>Enable braille support. Requires SDL.</dd> 
<dt><b>--delete-disk</b></dt> 
<dd>Delete the disk image and EFI variables</dd> 
<dt><b>--delete-vm</b></dt> 
<dd>Delete the entire VM and its configuration</dd> 
<dt><b>--display</b></dt> 
<dd>Select display backend. 'gtk' (default), 'sdl', 'cocoa', 'none', 'spice' or 'spice-app'</dd> 
<dt><b>--fullscreen</b></dt> 
<dd>Starts VM in full screen mode (Ctl+Alt+f to exit)</dd> 
<dt><b>--ignore-msrs-always</b></dt> 
<dd>Configure KVM to always ignore unhandled machine-specific registers</dd> 
<dt><b>--kill</b></dt> 
<dd>Kill the VM process if it is running</dd> 
<dt><b>--offline</b></dt> 
<dd>Override all network settings and start the VM offline</dd> 
<dt><b>--shortcut</b></dt> 
<dd>Create a desktop shortcut</dd> 
<dt><b>--snapshot apply &lt;tag&gt;</b></dt> 
<dd>Apply/restore a snapshot.</dd> 
<dt><b>--snapshot create &lt;tag&gt;</b></dt> 
<dd>Create a snapshot.</dd> 
<dt><b>--snapshot delete &lt;tag&gt;</b></dt> 
<dd>Delete a snapshot.</dd> 
<dt><b>--snapshot info</b></dt> 
<dd>Show disk/snapshot info.</dd> 
<dt><b>--status-quo</b></dt> 
<dd>Do not commit any changes to disk/snapshot.</dd> 
<dt><b>--viewer &lt;viewer&gt;</b></dt> 
<dd>Choose an alternative viewer. @Options: 'spicy' (default), 'remote-viewer', 'none'</dd> 
<dt><b>--width &lt;width&gt;</b></dt> 
<dd>Set VM screen width; requires '--height'</dd> 
<dt><b>--height &lt;height&gt;</b></dt> 
<dd>Set VM screen height; requires '--width'</dd> 
<dt><b>--ssh-port &lt;port&gt;</b></dt> 
<dd>Set SSH port manually</dd> 
<dt><b>--spice-port &lt;port&gt;</b></dt> 
<dd>Set SPICE port manually</dd> 
<dt><b>--public-dir &lt;path&gt;</b></dt> 
<dd>Expose share directory. @Options: '' (default: xdg-user-dir PUBLICSHARE), '', 'none'</dd> 
<dt><b>--monitor &lt;type&gt;</b></dt> 
<dd>Set monitor connection type. @Options: 'socket' (default), 'telnet', 'none'</dd> 
<dt><b>--monitor-telnet-host &lt;ip/host&gt;</b></dt> 
<dd>Set telnet host for monitor. (default: 'localhost')</dd> 
<dt><b>--monitor-telnet-port &lt;port&gt;</b></dt> 
<dd>Set telnet port for monitor. (default: '4440')</dd> 
<dt><b>--monitor-cmd &lt;cmd&gt;</b></dt> 
<dd>Send command to monitor if available. (Example: system_powerdown)</dd> 
<dt><b>--serial &lt;type&gt;</b></dt> 
<dd>Set serial connection type. @Options: 'socket' (default), 'telnet', 'none'</dd> 
<dt><b>--serial-telnet-host &lt;ip/host&gt;</b></dt> 
<dd>Set telnet host for serial. (default: 'localhost')</dd> 
<dt><b>--serial-telnet-port &lt;port&gt;</b></dt> 
<dd>Set telnet port for serial. (default: '6660')</dd> 
<dt><b>--keyboard &lt;type&gt;</b></dt> 
<dd>Set keyboard. @Options: 'usb' (default), 'ps2', 'virtio'</dd> 
<dt><b>--keyboard_layout &lt;layout&gt;</b></dt> 
<dd>Set keyboard layout: 'en-us' (default)</dd> 
<dt><b>--mouse &lt;type&gt;</b></dt> 
<dd>Set mouse. @Options: 'tablet' (default), 'ps2', 'usb', 'virtio'</dd> 
<dt><b>--usb-controller &lt;type&gt;</b></dt> 
<dd>Set usb-controller. @Options: 'ehci' (default), 'xhci', 'none'</dd> 
<dt><b>--sound-card &lt;type&gt;</b></dt> 
<dd>Set sound card. @Options: 'intel-hda' (default), 'ac97', 'es1370', 'sb16', 'none'</dd> 
<dt><b>--extra_args &lt;arguments&gt;</b></dt> 
<dd>Pass additional arguments to qemu</dd> 
<dt><b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>quickemu --vm ubuntu-mate-22.04.conf</b></dt> 
<dd>Launches the VM specified in the file <i>ubuntu-mate-22.04.conf</i></dd>
</dl> <h2>Introduction</h2>
<p><b>Quickemu</b> is a wrapper for the excellent <a href="https://www.qemu.org/">QEMU</a> that automatically <i>&quot;does the right thing&quot;</i> when creating virtual machines. No requirement for exhaustive configuration options. You decide what operating system you want to run and Quickemu takes care of the rest 🤖</p>
<ul> <li>quickget <b>automatically downloads the upstream OS</b> and creates the configuration 📀</li> <li>quickemu enumerates your hardware and launches the virtual machine with the <b>optimum configuration best suited to your</b> <b>computer</b> ⚡️</li>
</ul>
<p>The original objective of the project was to <a href="https://github.com/quickemu-project/quickemu/wiki/02-Create-Linux-virtual-machines">enable quick testing of Linux distributions</a> where the virtual machines and their configuration can be stored anywhere (such as external USB storage or your home directory) and no elevated permissions are required to run the virtual machines.</p>
<p><b>Today, Quickemu includes comprehensive support for </b><a href="https://github.com/quickemu-project/quickemu/wiki/03-Create-macOS-virtual-machines">macOS</a>, <a href="https://github.com/quickemu-project/quickemu/wiki/04-Create-Windows-virtual-machines">Windows</a>, most of the BSDs, novel non-Linux operating systems such as FreeDOS, Haiku, KolibriOS, OpenIndiana, ReactOS, and more.</p> <h2>Features</h2>
<ul> <li>Host support for <b>Linux and macOS</b></li> <li><b>macOS</b> Sequoia, Sonoma, Ventura, Monterey, Big Sur, Catalina &amp; Mojave</li> <li><b>Windows</b> 10 and 11 including TPM 2.0</li> <li><b>Windows Server</b> 2022 2019 2016</li> <li><b>ARM64 guest support</b> for running aarch64 VMs (native on ARM hosts, emulated on x86_64)</li> <li><a href="https://ubuntu.com/desktop">Ubuntu</a> and all the <b></b><a href="https://ubuntu.com/download/flavours">official Ubuntu flavours</a></li> <li><b>Nearly 1000 operating system editions are supported!</b></li> <li>Full SPICE support including host/guest clipboard sharing</li> <li>VirtIO-webdavd file sharing for Linux and Windows guests</li> <li>VirtIO-9p file sharing for Linux and macOS guests</li> <li><a href="https://wiki.qemu.org/Features/GuestAgent">QEMU Guest Agent support</a>; provides access to a system-level agent via standard QMP commands</li> <li>Samba file sharing for Linux, macOS and Windows guests (<i>if</i> <i></i><i>smbd</i><i> is installed on the host</i>)</li> <li>VirGL acceleration</li> <li>USB device pass-through</li> <li>Smartcard pass-through</li> <li>Automatic SSH port forwarding to guests</li> <li>Network port forwarding</li> <li>Full duplex audio</li> <li>Braille support</li> <li>EFI (with or without SecureBoot) and Legacy BIOS boot</li>
</ul> <h3>As featured on</h3>
<p><a href="https://linuxmatters.sh">Linux Matters</a> podcast! The presenters of Linux Matters 🐧🎙️ are the creators of each of the principal Quickemu projects. We discussed Quickemu's 2024 reboot in <a href="https://linuxmatters.sh/30">Episode 30 - Quickemu Rising From the Bashes</a>.</p>
<p>  Linux Matters Podcast</p>
<p>When installing from source, you will need to install the following requirements manually:</p>
<ul> <li><a href="https://www.qemu.org/">QEMU</a> (<i>6.0.0 or newer</i>) <b>with GTK, SDL, SPICE &amp; VirtFS</b> <b>support</b></li> <li><a href="https://www.gnu.org/software/bash/">bash</a> (<i>4.0 or newer</i>)</li> <li><a href="https://www.gnu.org/software/coreutils/">Coreutils</a></li> <li><a href="https://curl.se/">curl</a></li> <li><a href="https://github.com/tianocore/edk2">EDK II</a></li> <li><a href="https://www.gnu.org/software/gawk/">gawk</a></li> <li><a href="https://www.gnu.org/software/grep/">grep</a></li> <li><a href="https://gitlab.freedesktop.org/mesa/demos">glxinfo</a></li> <li><a href="https://stedolan.github.io/jq/">jq</a></li> <li><a href="https://wiki.linuxfoundation.org/lsb/start">LSB</a></li> <li><a href="https://github.com/pciutils/pciutils">pciutils</a></li> <li><a href="https://gitlab.com/procps-ng/procps">procps</a></li> <li><a href="https://www.python.org/">python3</a></li> <li><a href="http://cdrtools.sourceforge.net/private/cdrecord.html">mkisofs</a></li> <li><a href="https://github.com/gregkh/usbutils">usbutils</a></li> <li><a href="https://github.com/karelzak/util-linux">util-linux</a>; including uuidgen</li> <li><a href="https://www.gnu.org/software/sed/">sed</a></li> <li><a href="http://www.dest-unreach.org/socat/">socat</a></li> <li><a href="https://gitlab.freedesktop.org/spice/spice-gtk">spicy</a></li> <li><a href="https://github.com/stefanberger/swtpm">swtpm</a></li> <li><a href="https://www.freedesktop.org/wiki/Software/xdg-user-dirs/">xdg-user-dirs</a></li> <li><a href="https://gitlab.freedesktop.org/xorg/app/xrandr">xrandr</a></li> <li><a href="http://zsync.moria.org.uk/">zsync</a></li> <li><a href="http://www.info-zip.org/UnZip.html">unzip</a></li>
</ul>
<p>For Ubuntu, Debian, Fedora, Arch and NixOS hosts the native packaging or <a href="https://launchpad.net/~flexiondotorg/+archive/ubuntu/quickemu">ppa</a>, <a href="https://aur.archlinux.org/packages/quickemu">AUR</a> or <a href="https://github.com/NixOS/nixpkgs/tree/master/pkgs/development/quickemu">nix</a> packaging will take care of the dependencies. For other host distributions or operating systems it will be necessary to install the above requirements or their equivalents.</p>
<p>These examples may save a little typing:</p> <h3>Install requirements on Debian hosts</h3>
<p>These should be handled by dependencies in Trixie and later. For earlier versions (and their derivatives):</p>
<dl> 
 
<dd> <pre>sudo apt-get install bash coreutils curl genisoimage grep jq mesa-utils ovmf pciutils procps python3 qemu sed socat spice-client-gtk swtpm-tools unzip usbutils util-linux xdg-user-dirs xrandr zsync 
    </pre> </dd>
</dl> <h3>Install requirements on Fedora hosts</h3>
<p>These are handled natively for Fedora 41 on. For earlier versions:</p>
<dl> 
 
<dd> <pre>sudo dnf install bash coreutils curl edk2-tools genisoimage grep jq mesa-demos pciutils procps python3 qemu sed socat spice-gtk-tools swtpm unzip usbutils util-linux uuidgen-runtime xdg-user-dirs xrandr zsync
    </pre> </dd>
</dl> <h3>Install requirements on Gentoo</h3>
<p>Please note that you may have to use sys-firmware/edk2-ovmf instead of sys-firmware/edk2-ovmf-bin - depending on how your system is configured.</p>
<dl> 
 
<dd> <pre>sudo emerge --ask --noreplace app-emulation/qemu \
 app-shells/bash \
 sys-apps/coreutils \
 net-misc/curl \
 sys-firmware/edk2-ovmf-bin \
 sys-apps/gawk \
 sys-apps/grep \
 x11-apps/mesa-progs \
 app-misc/jq \
 sys-apps/pciutils \
 sys-process/procps \
 app-cdr/cdrtools \
 sys-apps/usbutils \
 sys-apps/util-linux \
 sys-apps/sed \
 net-misc/socat \
 app-emulation/spice \
 app-crypt/swtpm \
 x11-misc/xdg-user-dirs \
 x11-apps/xrandr \
 net-misc/zsync \
 app-arch/unzip
    </pre> </dd>
</dl> <h3>Install requirements on macOS hosts</h3>
<p>Install the Quickemu requirements using brew:</p>
<dl> 
 
<dd> <pre>brew install bash cdrtools coreutils jq python3 qemu usbutils samba socat swtpm zsync
    </pre> </dd>
</dl>
<p>Now clone the project:</p>
<dl> 
 
<dd> <pre>git clone https://github.com/quickemu-project/quickemu
cd quickemu
    </pre> </dd>
</dl> <h3></h3>
<p><a href="https://github.com/quickemu-project/quickemu/wiki/07-Alternative-frontends">Alternative Frontends</a></p> <h3>Quickgui</h3>
<p>While quickemu and quickget are designed for the terminal, a graphical user interface is also available:</p>
<dl> 
<dt>•</dt> 
<dd><b></b><a href="https://github.com/quickemu-project/quickgui">Quickgui</a> by <a href="https://github.com/marxjohnson">Mark Johnson</a> and <a href="https://github.com/ymauray">Yannick Mauray</a>.</dd>
</dl>
<p>To install Quickgui on Ubuntu:</p>
<dl> 
 
<dd> <pre>sudo add-apt-repository ppa:yannick-mauray/quickgui
sudo apt update
sudo apt install quickgui
    </pre> </dd>
</dl>
<p>Many thanks to <a href="https://github.com/Lukewh">Luke Wesley-Holley</a> and <a href="https://github.com/daPhipz">Philipp Kiemle</a> for creating the <b></b><a href="https://github.com/Lukewh/quickemu-icons">Quickemu icons</a> 🎨</p> <h3>Creating Linux guests 🐧</h3> <h3>Ubuntu</h3>
<p>quickget will automatically download an Ubuntu release and create the virtual machine configuration.</p>
<dl> 
 
<dd> <pre>quickget ubuntu 22.04
quickemu --vm ubuntu-22.04.conf
    </pre> </dd>
</dl>
<ul> <li>Complete the installation as normal.</li> <li>Post-install:</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Install the SPICE agent (spice-vdagent) in the guest to enable copy/paste and USB redirection</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>sudo apt install spice-vdagent</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Install the SPICE WebDAV agent (spice-webdavd) in the guest to enable file sharing.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>sudo apt install spice-webdavd</dd>
</dl> <h3>Ubuntu daily-live images</h3>
<p>quickget can also download/refresh daily-live images via zsync for Ubuntu developers and testers.</p>
<dl> 
 
<dd> <pre>quickget ubuntu daily-live
quickemu --vm ubuntu-daily-live.conf
    </pre> </dd>
</dl>
<p>You can run quickget ubuntu daily-live to refresh your daily development image as often as you like, it will even automatically switch to a new series.</p> <h3>Ubuntu Flavours</h3>
<p>All the official Ubuntu flavours are supported, just replace ubuntu with your preferred flavour.</p>
<p>The project <a href="https://github.com/quickemu-project/quickemu/wiki/02-Create-Linux-virtual-machines">wiki</a> may have further information.</p>
<ul> <li>edubuntu (Edubuntu)</li> <li>kubuntu (Kubuntu)</li> <li>lubuntu (Lubuntu)</li> <li>ubuntu-budgie (Ubuntu Budgie)</li> <li>ubuntucinnamon (Ubuntu Cinnamon)</li> <li>ubuntukylin (Ubuntu Kylin)</li> <li>ubuntu-mate (Ubuntu MATE)</li> <li>ubuntu-server (Ubuntu Server)</li> <li>ubuntustudio (Ubuntu Studio)</li> <li>ubuntu (Ubuntu)</li> <li>ubuntu-unity (Ubuntu Unity)</li> <li>xubuntu (Xubuntu)</li>
</ul>
<p>You can also use quickget with advanced options :</p>
<dl> 
 
<dd> <pre>   --arch           &lt;arch&gt;                    : Set architecture (arm64, aarch64, amd64, x86_64)
   --download       &lt;os&gt; &lt;release&gt; [edition]  : Download image; no VM configuration
   --create-config  &lt;os&gt; [path/url] [flags]   : Create VM config for an OS image
   --open-homepage  &lt;os&gt;                      : Open homepage for the OS
   --show           [os]                      : Show OS information
   --version                                  : Show version
   --help                                     : Show this help message
------------------------------------ Flags -------------------------------------
--create-config:
  --disable-unattended                        : Force quickget not to set up an unattended installation
-------------------------- For testing &amp; development ---------------------------
   --url            [os] [release] [edition]  : Show image URL(s)
   --check          [os] [release] [edition]  : Check image URL(s)
   --check-all-arch [os] [release] [edition]  : Check downloads for all architectures (amd64 and arm64)
   --list                                     : List all supported systems
   --list-csv                                 : List everything in csv format
   --list-json                                : List everything in json format
    </pre> </dd>
</dl>
<p>Here are some typical uses</p>
<dl> 
 
<dd> <pre>    # show an OS ISO download URL for {os} {release} [edition]
    quickget --url fedora 38 Silverblue
    # test if an OS ISO is available for {os} {release} [edition]
    quickget --check nixos unstable plasma5
    # open an OS distribution homepage in a browser
    quickget --open-homepage  ubuntu-mate
    # Only download image file into current directory, without creating VM
    quickget --download elementary 7.1
    </pre> </dd>
</dl>
<p>The --url, --check, and --download options are fully functional for all operating systems, including Windows and macOS.</p>
<p>Further information is available from the project <a href="https://github.com/quickemu-project/quickemu/wiki/06-Advanced-quickget-features">wiki</a></p> <h3>Other Operating Systems</h3>
<p>quickget also supports:</p>
<ul> <li>alma (AlmaLinux)</li> <li>alpine (Alpine Linux)</li> <li>android (Android x86)</li> <li>antix (Antix)</li> <li>archcraft (Archcraft)</li> <li>archlinux (Arch Linux)</li> <li>artixlinux (Artix Linux)</li> <li>azurelinux (Azure Linux)</li> <li>batocera (Batocera)</li> <li>bazzite (Bazzite)</li> <li>biglinux (BigLinux)</li> <li>blendos (BlendOS)</li> <li>bodhi (Bodhi)</li> <li>bunsenlabs (BunsenLabs)</li> <li>cachyos (CachyOS)</li> <li>centos-stream (CentOS Stream)</li> <li>chimeralinux (Chimera Linux)</li> <li>crunchbang++ (Crunchbangplusplus)</li> <li>debian (Debian)</li> <li>deepin (Deepin)</li> <li>devuan (Devuan)</li> <li>dragonflybsd (DragonFlyBSD)</li> <li>easyos (EasyOS)</li> <li>elementary (elementary OS)</li> <li>endeavouros (EndeavourOS)</li> <li>endless (Endless OS)</li> <li>fedora (Fedora)</li> <li>freebsd (FreeBSD)</li> <li>freedos (FreeDOS)</li> <li>garuda (Garuda Linux)</li> <li>gentoo (Gentoo)</li> <li>ghostbsd (GhostBSD)</li> <li>gnomeos (GNOME OS)</li> <li>guix (Guix)</li> <li>haiku (Haiku)</li> <li>kali (Kali)</li> <li>kdeneon (KDE Neon)</li> <li>kolibrios (KolibriOS)</li> <li>linuxlite (Linux Lite)</li> <li>linuxmint (Linux Mint)</li> <li>lmde (Linux Mint Debian Edition)</li> <li>maboxlinux (Mabox Linux)</li> <li>mageia (Mageia)</li> <li>manjaro (Manjaro)</li> <li>mxlinux (MX Linux)</li> <li>netboot (netboot.xyz)</li> <li>netbsd (NetBSD)</li> <li>nitrux (Nitrux)</li> <li>nixos (NixOS)</li> <li>nwg-shell (nwg-shell)</li> <li>openbsd (OpenBSD)</li> <li>openindiana (OpenIndiana)</li> <li>opensuse (openSUSE)</li> <li>oraclelinux (Oracle Linux)</li> <li>parrotsec (Parrot Security)</li> <li>pclinuxos (PCLinuxOS)</li> <li>peppermint (PeppermintOS)</li> <li>popos (Pop!_OS)</li> <li>porteus (Porteus)</li> <li>primtux (PrimTux)</li> <li>proxmox-ve (Proxmox VE)</li> <li>pureos (PureOS)</li> <li>reactos (ReactOS)</li> <li>rebornos (RebornOS)</li> <li>rockylinux (Rocky Linux)</li> <li>siduction (Siduction)</li> <li>slackware (Slackware)</li> <li>slax (Slax)</li> <li>slint (Slint)</li> <li>slitaz (SliTaz)</li> <li>solus (Solus)</li> <li>sparkylinux (SparkyLinux)</li> <li>spirallinux (SpiralLinux)</li> <li>tails (Tails)</li> <li>tinycore (Tiny Core Linux)</li> <li>trisquel (Trisquel)</li> <li>tuxedo-os (Tuxedo OS)</li> <li>vanillaos (Vanilla OS)</li> <li>void (Void Linux)</li> <li>zorin (Zorin OS)</li>
</ul> <h3></h3>
<p><a href="https://github.com/quickemu-project/quickemu/wiki/02-Create-Linux-virtual-machines#manually-create-linux-guests">Custom Linux guests</a>Or you can download a Linux image and manually create a VM configuration.</p>
<ul> <li>Download a .iso image of a Linux distribution</li> <li>Create a VM configuration file; for example debian-bullseye.conf</li>
</ul>
<dl> 
 
<dd> <pre>guest_os=&quot;linux&quot;
disk_img=&quot;debian-bullseye/disk.qcow2&quot;
iso=&quot;debian-bullseye/firmware-11.0.0-amd64-DVD-1.iso&quot;
    </pre> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Use quickemu to start the virtual machine:</dd>
<dd> <pre>quickemu --vm debian-bullseye.conf
    </pre> </dd></dl>
<ul> <li>Complete the installation as normal.</li> <li>Post-install:</li>
</ul> <ul> <li>Install the SPICE agent (spice-vdagent) in the guest to enable copy/paste and USB redirection.</li> <li>Install the SPICE WebDAV agent (spice-webdavd) in the guest to enable file sharing.</li>
</ul> <h3>Supporting old Linux distros</h3>
<p>If you want to run an old Linux , from 2016 or earlier, change the guest_os to linux_old. This will enable the vmware-svga graphics driver which is better supported on older distros.</p> <h3></h3>
<p><a href="https://github.com/quickemu-project/quickemu/wiki/03-Create-macOS-virtual-machines#automatically-create-macos-guests">Creating macOS Guests</a> 🍏 <b>Installing macOS in a VM can be a bit finicky, if you encounter</b> <b>problems, </b><a href="https://github.com/quickemu-project/quickemu/discussions">check the Discussions</a> for solutions or ask for help there 🛟</p>
<p>quickget automatically downloads a macOS recovery image and creates a virtual machine configuration.</p>
<p>Note: Some VPN users may need to <a href="https://github.com/quickemu-project/quickemu/issues/1391#issuecomment-3506845235">turn off their VPN</a> in order to download a recovery image. Some other users may find <a href="https://github.com/quickemu-project/quickemu/issues/1391#issuecomment-2429146013">using a VPN</a> necessary in order to download a recovery image.</p>
<dl> 
 
<dd> <pre>quickget macos big-sur
quickemu --vm macos-big-sur.conf
    </pre> </dd>
</dl>
<p>macOS mojave, catalina, big-sur, monterey, ventura and sonoma are supported.</p>
<ul> <li>Use cursor keys and enter key to select the <b>macOS Base System</b></li> <li>From <b>macOS Utilities</b></li>
</ul> <dl> 
<dt>•</dt> 
<dd>Click <b>Disk Utility</b> and <b>Continue</b></dd>
</dl> <ul> <li>Select QEMU HARDDISK Media (~103.08GB) from the list (on Big Sur and above use Apple Inc. VirtIO Block Device) and click <b>Erase</b>.</li> <li>Enter a Name: for the disk</li> <li>If you are installing macOS Mojave or later (Catalina, Big Sur, Monterey, Ventura and Sonoma), choose any of the APFS options as the filesystem. MacOS Extended may not work.</li>
</ul> <ul> <li>Click <b>Erase</b>.</li> <li>Click <b>Done</b>.</li> <li>Close Disk Utility</li>
</ul> <dl> 
<dt>•</dt> 
<dd>From <b>macOS Utilities</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Click <b>Reinstall macOS</b> and <b>Continue</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Complete the installation as you normally would.</dd>
</dl> <ul> <li>On the first reboot use cursor keys and enter key to select <b>macOS</b> <b>Installer</b></li> <li>On the subsequent reboots use cursor keys and enter key to select the disk you named</li>
</ul> <ul> <li>Once you have finished installing macOS you will be presented with an the out-of-the-box first-start wizard to configure various options and set up your username and password</li> <li>OPTIONAL: After you have concluded the out-of-the-box wizard, you may want to enable the TRIM feature that the computer industry created for SSD disks. This feature in our macOS installation will allow QuickEmu to compact (shrink) your macOS disk image whenever you delete files inside the Virtual Machine. Without this step your macOS disk image will only ever get larger and will not shrink even when you delete lots of data inside macOS.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>To enable TRIM, open the Terminal application and type the following command followed by pressing enter to tell macos to use the TRIM command on the hard disk when files are deleted:</dd>
<dd> <pre>sudo trimforce enable
    </pre> </dd></dl>
<p>You will be prompted to enter your account's password to gain the privilege needed. Once you've entered your password and pressed enter the command will request confirmation in the form of two questions that require you to type y (for a &quot;yes&quot; response) followed by enter to confirm.</p>
<p>If you press enter without first typing y the system will consider that a negative response as though you said &quot;no&quot;:</p>
<dl> 
 
<dd> <pre>IMPORTANT NOTICE: This tool force-enables TRIM for all relevant attached devices, even though such devices may not have been validated for data integrity while using TRIM. Use of this tool to enable TRIM may result in unintended data loss or data corruption. It should not be used in a commercial operating environment or with important data. Before using this tool, you should back up all of your data and regularly back up data while TRIM is enabled. This tool is provided on an &quot;as is&quot; basis. APPLE MAKES NO WARRANTIES, EXPRESS OR IMPLIED, INCLUDING WITHOUT LIMITATION THE IMPLIED WARRANTIES OF NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE, REGARDING THIS TOOL OR ITS USE ALONE OR IN COMBINATION WITH YOUR DEVICES, SYSTEMS, OR SERVICES. BY USING THIS TOOL TO ENABLE TRIM, YOU AGREE THAT, TO THE EXTENT PERMITTED BY APPLICABLE LAW, USE OF THE TOOL IS AT YOUR SOLE RISK AND THAT THE ENTIRE RISK AS TO SATISFACTORY QUALITY, PERFORMANCE, ACCURACY AND EFFORT IS WITH YOU.
Are you sure you with to proceed (y/N)?
    </pre> </dd>
</dl>
<p>And a second confirmation once you've confirmed the previous one:</p>
<dl> 
 
<dd> <pre>Your system will immediately reboot when this is complete.
Is this OK (y/N)?
    </pre> </dd>
</dl>
<p>As the last message states, your system will automatically reboot as soon as the command completes.</p>
<p>The default macOS configuration looks like this:</p>
<dl> 
 
<dd> <pre>guest_os=&quot;macos&quot;
img=&quot;macos-big-sur/RecoveryImage.img&quot;
disk_img=&quot;macos-big-sur/disk.qcow2&quot;
macos_release=&quot;big-sur&quot;
    </pre> </dd>
</dl>
<ul> <li>guest_os=&quot;macos&quot; instructs Quickemu to optimise for macOS.</li> <li>macos_release=&quot;big-sur&quot; instructs Quickemu to optimise for a particular macOS release.</li>
</ul> <ul> <li>For example VirtIO Network and Memory Ballooning are available in Big Sur and newer, but not previous releases.</li> <li>And VirtIO Block Media (disks) are supported/stable in Catalina and newer.</li>
</ul> <h2>macOS compatibility</h2>
<p>There are some considerations when running macOS via Quickemu.</p>
<dl> 
<dt>•</dt> 
<dd>Supported macOS releases:</dd>
</dl> <ul> <li>Mojave</li> <li>Catalina</li> <li>Big Sur</li> <li>Monterey</li> <li>Ventura</li> <li>Sonoma</li>
</ul> <ul> <li>quickemu will automatically download the required <a href="https://github.com/acidanthera/OpenCorePkg">OpenCore</a> bootloader and OVMF firmware from <a href="https://github.com/kholia/OSX-KVM">OSX-KVM</a>.</li> <li>Optimised by default, but no GPU acceleration is available.</li>
</ul> <ul> <li>Host CPU vendor is detected and guest CPU is optimised accordingly.</li> <li><a href="https://www.kraxel.org/blog/2019/06/macos-qemu-guest/">VirtIO Block Media</a> is used for the system disk where supported.</li> <li><a href="http://philjordan.eu/osx-virt/">VirtIO usb-tablet</a> is used for the mouse.</li> <li>VirtIO Network (virtio-net) is supported and enabled on macOS Big Sur and newer, but earlier releases use vmxnet3.</li> <li>VirtIO Memory Ballooning is supported and enabled on macOS Big Sur and newer but disabled for other support macOS releases.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>USB host and SPICE pass-through is:</dd>
</dl> <ul> <li>UHCI (USB 2.0) on macOS Catalina and earlier.</li> <li>XHCI (USB 3.0) on macOS Big Sur and newer.</li>
</ul> <ul> <li>Display resolution can be changed via quickemu using --width and --height command line arguments.</li> <li><b>Full Duplex audio requires </b><a href="https://github.com/chris1111/VoodooHDA-OC">VoodooHDA OC</a> or pass-through a USB audio-device to the macOS guest VM.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>NOTE! <a href="https://disable-gatekeeper.github.io/">Gatekeeper</a> and <a href="https://developer.apple.com/documentation/security/disabling_and_enabling_system_integrity_protection">System Integrity Protection (SIP)</a> need to be disabled to install VoodooHDA OC</dd>
</dl> <ul> <li>File sharing between guest and host is available via <a href="https://wiki.qemu.org/Documentation/9psetup">virtio-9p</a> and <a href="https://gitlab.gnome.org/GNOME/phodav/-/merge_requests/24">SPICE webdavd</a>.</li> <li>Copy/paste via SPICE agent is <b>not available on macOS</b>.</li>
</ul> <h2>macOS App Store</h2>
<p>If you see <i>&quot;Your device or computer could not be</i> <i>verified&quot;</i> when you try to login to the App Store, make sure that your wired ethernet device is en0. Use ifconfig in a terminal to verify this.</p>
<p>If the wired ethernet device is not en0, then then go to <i>System Preferences</i> -&gt; <i>Network</i>, delete all the network devices and apply the changes. Next, open a terminal and run the following:</p>
<dl> 
 
<dd> <pre>sudo rm /Library/Preferences/SystemConfiguration/NetworkInterfaces.plist
    </pre> </dd>
</dl>
<p>Now reboot, and the App Store should work.</p>
<p>There may be further advice and information about macOS guests in the project <a href="https://github.com/quickemu-project/quickemu/wiki/03-Create-macOS-virtual-machines#automatically-create-macos-guests">wiki</a>.</p> <h3></h3>
<p><a href="https://github.com/quickemu-project/quickemu/wiki/04-Create-Windows-virtual-machines">Creating Windows guests</a> 🪟 quickget can download <a href="https://www.microsoft.com/software-download/windows10"><b>Windows 10</b></a> and <a href="https://www.microsoft.com/software-download/windows11"><b>Windows 11</b></a> automatically and create an optimised virtual machine configuration. This configuration also includes the <a href="https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/">VirtIO drivers for Windows</a>.</p>
<p><b>Windows 8.1</b> is also supported but doesn't feature any automated installation or driver optimisation.</p>
<p>quickget can also download <a href="https://www.microsoft.com/en-us/evalcenter/download-windows-10-enterprise">Windows 10 LTSC</a> and Windows Server <a href="https://www.microsoft.com/en-us/evalcenter/download-windows-server-2012-r2">2012-r2</a>, <a href="https://www.microsoft.com/en-us/evalcenter/download-windows-server-2016">2016</a>, <a href="https://www.microsoft.com/en-us/evalcenter/download-windows-server-2019">2019</a>, and <a href="https://www.microsoft.com/en-us/evalcenter/download-windows-server-2022">2022</a>. No automated installation is supported for these releases.</p>
<dl> 
 
<dd> <pre>quickget windows 11
quickemu --vm windows-11.conf
    </pre> </dd>
</dl>
<ul> <li>Complete the installation as you normally would.</li> <li>All relevant drivers and services should be installed automatically.</li> <li>A local administrator user account is automatically created, with these credentials:</li>
</ul> <ul> <li>Username: Quickemu</li> <li>Password: quickemu</li>
</ul> <p>Further information is available from the project <a href="https://github.com/quickemu-project/quickemu/wiki/04-Create-Windows-virtual-machines">wiki</a></p> <h3>Configuration</h3>
<p>Here are the usage instructions:</p>
<dl> 
 
<dd> <pre>Usage
  quickemu --vm ubuntu.conf &lt;arguments&gt;
Arguments
  --access                          : Enable remote spice access support. 'local' (default), 'remote', 'clientipaddress'
  --braille                         : Enable braille support. Requires SDL.
  --cpu-pinning                     : Choose which host cores correspond to which guest cores.
  --delete-disk                     : Delete the disk image and EFI variables
  --delete-vm                       : Delete the entire VM and its configuration
  --display                         : Select display backend. 'gtk' (default), 'sdl', 'cocoa', 'none', 'spice' or 'spice-app'
  --fullscreen                      : Starts VM in full screen mode (Ctl+Alt+f to exit)
  --ignore-msrs-always              : Configure KVM to always ignore unhandled machine-specific registers
  --ignore-tsc-warning              : Skip TSC stability warning for macOS VMs on AMD
  --kill                            : Kill the VM process if it is running
  --offline                         : Override all network settings and start the VM offline
  --shortcut                        : Create a desktop shortcut
  --snapshot apply &lt;tag&gt;            : Apply/restore a snapshot.
  --snapshot create &lt;tag&gt;           : Create a snapshot.
  --snapshot delete &lt;tag&gt;           : Delete a snapshot.
  --snapshot info                   : Show disk/snapshot info.
  --status-quo                      : Do not commit any changes to disk/snapshot.
  --viewer &lt;viewer&gt;                 : Choose an alternative viewer. @Options: 'spicy' (default), 'remote-viewer', 'none'
  --width &lt;width&gt;                   : Set VM screen width; requires '--height'
  --height &lt;height&gt;                 : Set VM screen height; requires '--width'
  --ssh-port &lt;port&gt;                 : Set SSH port manually
  --spice-port &lt;port&gt;               : Set SPICE port manually
  --public-dir &lt;path&gt;               : Expose share directory. @Options: '' (default: xdg-user-dir PUBLICSHARE), '&lt;directory&gt;', 'none'
  --monitor &lt;type&gt;                  : Set monitor connection type. @Options: 'socket' (default), 'telnet', 'none'
  --monitor-telnet-host &lt;ip/host&gt;   : Set telnet host for monitor. (default: 'localhost')
  --monitor-telnet-port &lt;port&gt;      : Set telnet port for monitor. (default: '4440')
  --monitor-cmd &lt;cmd&gt;               : Send command to monitor if available. (Example: system_powerdown)
  --serial &lt;type&gt;                   : Set serial connection type. @Options: 'socket' (default), 'telnet', 'none'
  --serial-telnet-host &lt;ip/host&gt;    : Set telnet host for serial. (default: 'localhost')
  --serial-telnet-port &lt;port&gt;       : Set telnet port for serial. (default: '6660')
  --keyboard &lt;type&gt;                 : Set keyboard. @Options: 'usb' (default), 'ps2', 'virtio'
  --keyboard_layout &lt;layout&gt;        : Set keyboard layout: 'en-us' (default)
  --mouse &lt;type&gt;                    : Set mouse. @Options: 'tablet' (default), 'ps2', 'usb', 'virtio'
  --usb-controller &lt;type&gt;           : Set usb-controller. @Options: 'ehci' (default), 'xhci', 'none'
  --sound-card &lt;type&gt;               : Set sound card. @Options: 'intel-hda' (default), 'ac97', 'es1370', 'sb16', 'usb-audio', 'virtio-sound-pci', 'none'
  --sound-duplex &lt;type&gt;             : Set sound card duplex. @Options: 'hda-micro' (default: speaker/mic), 'hda-duplex' (line-in/line-out), 'hda-output' (output-only)
  --extra_args &lt;arguments&gt;          : Pass additional arguments to qemu
  --version                         : Print version
    </pre> </dd>
</dl> <h3>Desktop shortcuts</h3>
<p>Desktop shortcuts can be created for a VM, the shortcuts are saved in ~/.local/share/applications. Here is an example of how to create a shortcut.</p>
<dl> 
 
<dd> <pre>quickemu --vm ubuntu-22.04-desktop.conf --shortcut
    </pre> </dd>
</dl> <h3>References</h3>
<p>Useful reference that assisted the development of Quickemu.</p>
<dl> 
<dt>•</dt> 
<dd>General</dd>
</dl> <ul> <li><a href="https://qemu.readthedocs.io/en/latest/">QEMU's documentation!</a></li> <li><a href="https://pve.proxmox.com/wiki/Qemu/KVM_Virtual_Machines">https://pve.proxmox.com/wiki/Qemu/KVM_Virtual_Machines</a></li> <li><a href="https://www.kraxel.org/blog/2020/01/qemu-sound-audiodev/">https://www.kraxel.org/blog/2020/01/qemu-sound-audiodev/</a></li>
</ul> <dl> 
<dt>•</dt> 
<dd>macOS</dd>
</dl> <ul> <li><a href="https://www.nicksherlock.com/2020/06/installing-macos-big-sur-on-proxmox/">https://www.nicksherlock.com/2020/06/installing-macos-big-sur-on-proxmox/</a></li> <li><a href="https://passthroughpo.st/mac-os-adds-early-support-for-virtio-qemu/">https://passthroughpo.st/mac-os-adds-early-support-for-virtio-qemu/</a></li> <li><a href="https://github.com/kholia/OSX-KVM">https://github.com/kholia/OSX-KVM</a></li> <li><a href="https://github.com/thenickdude/KVM-Opencore">https://github.com/thenickdude/KVM-Opencore</a></li> <li><a href="https://gist.github.com/MCJack123/943eaca762730ca4b7ae460b731b68e7">https://gist.github.com/MCJack123/943eaca762730ca4b7ae460b731b68e7</a></li> <li><a href="https://github.com/acidanthera/OpenCorePkg/tree/master/Utilities/macrecovery">https://github.com/acidanthera/OpenCorePkg/tree/master/Utilities/macrecovery</a></li> <li><a href="https://www.kraxel.org/blog/2017/09/running-macos-as-guest-in-kvm/">https://www.kraxel.org/blog/2017/09/running-macos-as-guest-in-kvm/</a></li> <li><a href="https://www.nicksherlock.com/2017/10/passthrough-of-advanced-cpu-features-for-macos-high-sierra-guests/">https://www.nicksherlock.com/2017/10/passthrough-of-advanced-cpu-features-for-macos-high-sierra-guests/</a></li> <li><a href="http://philjordan.eu/osx-virt/">http://philjordan.eu/osx-virt/</a></li> <li><a href="https://github.com/Dids/clover-builder">https://github.com/Dids/clover-builder</a></li> <li><a href="https://mackie100projects.altervista.org">OpenCore Configurator</a></li>
</ul> <dl> 
<dt>•</dt> 
<dd>Windows</dd>
</dl> <ul> <li><a href="https://www.heiko-sieger.info/running-windows-10-on-linux-using-kvm-with-vga-passthrough/">https://www.heiko-sieger.info/running-windows-10-on-linux-using-kvm-with-vga-passthrough/</a></li> <li><a href="https://leduccc.medium.com/improving-the-performance-of-a-windows-10-guest-on-qemu-a5b3f54d9cf5">https://leduccc.medium.com/improving-the-performance-of-a-windows-10-guest-on-qemu-a5b3f54d9cf5</a></li> <li><a href="https://frontpagelinux.com/tutorials/how-to-use-linux-kvm-to-optimize-your-windows-10-virtual-machine/">https://frontpagelinux.com/tutorials/how-to-use-linux-kvm-to-optimize-your-windows-10-virtual-machine/</a></li> <li><a href="https://turlucode.com/qemu-command-line-args/">https://turlucode.com/qemu-command-line-args/</a></li> <li><a href="https://github.com/pbatard/Fido">https://github.com/pbatard/Fido</a></li> <li><a href="https://www.catapultsystems.com/blogs/create-zero-touch-windows-10-iso/">https://www.catapultsystems.com/blogs/create-zero-touch-windows-10-iso/</a></li>
</ul> <dl> 
<dt>•</dt> 
<dd>TPM</dd>
</dl> <ul> <li><a href="https://qemu-project.gitlab.io/qemu/specs/tpm.html">https://qemu-project.gitlab.io/qemu/specs/tpm.html</a></li> <li><a href="https://www.tecklyfe.com/how-to-create-a-windows-11-virtual-machine-in-qemu/">https://www.tecklyfe.com/how-to-create-a-windows-11-virtual-machine-in-qemu/</a></li>
</ul> <dl> 
<dt>•</dt> 
<dd>9p &amp; virtiofs</dd>
</dl> <ul> <li><a href="https://wiki.qemu.org/Documentation/9p">https://wiki.qemu.org/Documentation/9p</a></li> <li><a href="https://wiki.qemu.org/Documentation/9psetup">https://wiki.qemu.org/Documentation/9psetup</a></li> <li><a href="https://www.kraxel.org/blog/2019/06/macos-qemu-guest/">https://www.kraxel.org/blog/2019/06/macos-qemu-guest/</a></li> <li><a href="https://superuser.com/questions/628169/how-to-share-a-directory-with-the-host-without-networking-in-qemu">https://superuser.com/questions/628169/how-to-share-a-directory-with-the-host-without-networking-in-qemu</a></li> <li><a href="https://virtio-fs.gitlab.io/">https://virtio-fs.gitlab.io/</a></li>
</ul> <h2>AUTHORS</h2>
<p>Written by Martin Wimpress.</p> <h2>BUGS</h2>
<p>Submit bug reports online at: <a href="https://github.com/quickemu-project/quickemu/issues">https://github.com/quickemu-project/quickemu/issues</a></p> <h2>SEE ALSO</h2>
<p>Full sources at: <a href="https://github.com/quickemu-project/quickemu">https://github.com/quickemu-project/quickemu</a></p>
<p>quickemu_conf(5), quickget(1), quickgui(1)</p> <h2>AUTHORS</h2>
<p>Martin Wimpress.</p>
