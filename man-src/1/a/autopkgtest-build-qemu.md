---
title: "autopkgtest-build-qemu(1)"
name: "autopkgtest-build-qemu"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-build-qemu/"
description: "autopkgtest-build-qemu – Create autopkgtest virtual machine images for autopkgtest-virt-qemu"
---

<p>autopkgtest-build-qemu – Create autopkgtest virtual machine images for autopkgtest-virt-qemu</p>
 <h2>SYNOPSIS</h2>
<p>autopkgtest-build-qemu [OPTIONS] RELEASE IMAGE</p><p>Deprecated form:</p><p>autopkgtest-build-qemu [OPTIONS] RELEASE IMAGE MIRROR [ARCHITECTURE] [SCRIPT] [SIZE]</p><h2>DESCRIPTION</h2>
<p><b>autopkgtest-build-qemu</b> creates virtual machine images suitable for use with autopkgtest's QEMU runner <b>autopkgtest-virt-qemu</b>(1).</p>
<p>Under the hood, it uses <b>vmdb2</b>(1) to create the images.</p>
<p>Note that you need to call this as root, unless <b>fakemachine</b>(1) is available. fakemachine is currently only available on x86_64.</p>
 <h2>POSITIONAL PARAMETERS</h2>
<dl> 
<dt><i>RELEASE</i></dt> 
<dd> <p>The release to download from the <i>MIRROR</i>. This parameter is required.</p>  </dd> 
<dt><i>IMAGE</i></dt> 
<dd> <p>The file to write, in qcow2 format. This parameter is required.</p>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mirror=</b><i>MIRROR</i></dt> 
<dd> <p>Specify which distribution to install. It defaults to <i>http://deb.debian.org/debian</i> (i.e. Debian), but you can pass a mirror of any Debian derivative.</p> <p>The third positional parameter is a deprecated way to specify this.</p>  </dd> 
<dt><b>--keyring=</b><i>KEYRING</i></dt> 
<dd> <p>Specify the path to a keyring used to verify the apt repository. By default, the choice of keyring will be left to debootstrap. This option is mainly useful for use with a Debian derivative in conjunction with the --mirror option.</p>  </dd> 
<dt><b>--architecture=</b><i>ARCHITECTURE</i></dt> 
<dd> <p>Set the architecture for the virtual machine image, specified as a <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) architecture. If omitted, the host architecture is assumed.</p> <p><b>--arch=</b><i>ARCH</i> is an alias for this option.</p> <p>The fourth positional parameter is a deprecated way to specify this.</p>  </dd> 
<dt><b>--script=</b><i>SCRIPT</i></dt> 
<dd> <p>Specifies a user script that will be called with the root filesystem of the image as its first parameter. This script can them make any necessary modifications to the root filesystem.</p> <p>The script must be a POSIX shell script, and should not depend on bash-specific features. This script will be executed inside a <b><a href="/docs/linux/man/1-chroot/">chroot</a></b>(1) call in the virtual machine root filesystem.</p> <p>The fifth positional parameter is a deprecated way to specify this.</p>  </dd> 
<dt><b>--size=</b><i>SIZE</i></dt> 
<dd> <p>Specifies the image size for the virtual machine, defaulting to 25G.</p> <p>The sixth positional parameter is a deprecated way to specify this.</p>  </dd> 
<dt><b>--apt-proxy=</b><i>PROXY</i></dt> 
<dd> <p>Specify an apt proxy to use in the virtual machine. By default, if you have an apt proxy configured on the host, the virtual machine will automatically use this, otherwise there is no default.</p> <p><b>--apt-proxy=DIRECT</b> can be used to force an apt proxy on the host to be ignored.</p>  </dd> 
<dt><b>--boot=auto</b>|<b>bios</b>|<b>efi</b>|<b>ieee1275</b>|<b>none</b></dt> 
<dd> <p>Select the way the generated image will expect to be booted.</p> <p><b>auto</b> chooses a suitable boot mode for the architecture, and is the default.</p> <p><b>bios</b> installs an x86 BIOS bootloader on i386 or amd64. <b>auto</b> selects this mode on i386 or amd64.</p> <p><b>efi</b> installs an EFI bootloader on any architecture for which <b>vmdb2(1)</b> supports it, which currently means amd64, arm64, armhf or i386. The <b>--efi</b> option is an alias for this mode. <b>auto</b> selects this mode on arm64 or armhf.</p> <p><b>ieee1275</b> installs an IEEE 1275 (OpenFirmware) bootloader on ppc64el. <b>auto</b> selects this mode on ppc64el.</p> <p><b>none</b> does not do anything special. The image will not be bootable unless the specified <b>--script</b> arranges for a suitable bootloader to be installed, or the <b>autopkgtest-virt-qemu</b>(1) <b>--qemu-options</b> boot the image specially (for example by specifying a kernel directly).</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the <b>$AUTOPKGTEST_KEEP_APT_SOURCES</b> environment variable is set to a non-empty value, <b>autopkgtest-build-qemu</b> will keep whatever <b>/etc/apt/sources.list</b> was created by <b>debootstrap</b>.</p>
<p>Otherwise, if the <b>$AUTOPKGTEST_APT_SOURCES_FILE</b> environment variable is set to a non-empty value, for example <b>AUTOPKGTEST_APT_SOURCES_FILE=/home/me/mydistro/sources.list</b>, then <b>autopkgtest-build-qemu</b> will read that file (on the host system) and use it to populate <b>/etc/apt/sources.list</b> in the virtual machine; or if the <b>$AUTOPKGTEST_APT_SOURCES</b> environment variable is set to a non-empty value, for example <b>AUTOPKGTEST_APT_SOURCES=$(cat /home/me/mydistro/sources.list)</b>, <b>autopkgtest-build-qemu</b> will write it directly into <b>/etc/apt/sources.list</b> in the virtual machine.</p>
<p>When <b>$AUTOPKGTEST_APT_SOURCES_FILE</b> or <b>$AUTOPKGTEST_APT_SOURCES</b> contain sources in the deb822 format, then sources are written to <b>/etc/apt/sources.list.d/&lt;distro&gt;.sources</b> in the virtual machine, rather than <b>/etc/apt/sources.list.</b></p>
<p>You can specify an apt proxy to use in the virtual machine in the <b>$AUTOPKGTEST_APT_PROXY</b> environment variable. If you have an apt proxy configured on the host, the virtual machine will automatically use this, otherwise there is no default.</p>
 <h2>EXAMPLES</h2>
<p># autopkgtest-build-qemu unstable /path/to/debian-unstable.img</p>

<p>$ sudo autopkgtest-build-qemu stable /path/to/debian-stable-i386.img i386</p>

<p>$ sudo autopkgtest-build-qemu bionic /path/to/ubuntu-bionic.img http://archive.ubuntu.com/ubuntu</p>
 <h2>SEE ALSO</h2>
<p><b>autopkgtest-virt-qemu</b>(1), <b>vmdb2</b>(1), <b>autopkgtest</b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p><b>autopkgtest-build-qemu</b> was written by Antonio Terceiro &lt;terceirio@debian.org&gt;</p>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2018 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
