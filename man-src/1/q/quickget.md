---
title: "quickget(1)"
name: "quickget"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quickget/"
description: "quickget – download and prepare materials for building a quickemu VM"
---

<p>quickget – download and prepare materials for building a quickemu VM</p> <h2>SYNOPSIS</h2>
<pre><code>quickget [os] [release] [edition] | [OPTION]*</code></pre><h2>DESCRIPTION</h2>
<p><b>quickget</b> will download the requisite materials and prepare a configuration for quickemu to use to build and run</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[OS] [Release] [Edition]</b></dt> 
<dd>specify the OS and release (and optional edition) if insufficient input is provided a list of missing options will be reported and the script will exit. Editions may not apply and will be defaulted if not provided.</dd> 
<dt><b>--download</b> [edition]</dt> 
<dd>Download image; no VM configuration</dd> 
<dt><b>--create-config</b> [path/url]</dt> 
<dd>Create VM config for a OS image</dd> 
<dt><b>--open-homepage</b></dt> 
<dd>Open homepage for the OS</dd> 
<dt><b>--show</b> [os]</dt> 
<dd>Show OS information</dd> 
<dt><b>--url</b> [os] [release] [edition]</dt> 
<dd>Show image URL(s)</dd> 
<dt><b>--check</b> [os] [release] [edition]</dt> 
<dd>Check image URL(s)</dd> 
<dt><b>--list</b></dt> 
<dd>List all supported systems</dd> 
<dt><b>--list-csv</b></dt> 
<dd>List everything in csv format</dd> 
<dt><b>--list-json</b></dt> 
<dd>List everything in json format</dd> 
<dt><b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>--help</b></dt> 
<dd>Show this help message</dd>
</dl> <h2>NOTES</h2> <h3>Creating Linux guests 🐧</h3> <h3>Ubuntu</h3>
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
</ul> <p>Further information is available from the project <a href="https://github.com/quickemu-project/quickemu/wiki/04-Create-Windows-virtual-machines">wiki</a></p> <h2>AUTHORS</h2>
<p>Written by Martin Wimpress.</p> <h2>BUGS</h2>
<p>Submit bug reports online at: <a href="https://github.com/quickemu-project/quickemu/issues">https://github.com/quickemu-project/quickemu/issues</a></p> <h2>SEE ALSO</h2>
<p>Full sources at: <a href="https://github.com/quickemu-project/quickemu">https://github.com/quickemu-project/quickemu</a></p>
<p>quickemu(1), quickemu_conf(5), quickgui(1)</p> <h2>AUTHORS</h2>
<p>Martin Wimpress.</p>
