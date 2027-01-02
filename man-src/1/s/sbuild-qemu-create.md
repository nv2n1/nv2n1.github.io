---
title: "sbuild-qemu-create(1)"
name: "sbuild-qemu-create"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-qemu-create/"
description: "sbuild-qemu-create – QEMU image creator for sbuild"
---

<p>sbuild-qemu-create – QEMU image creator for sbuild</p> <h2>SYNOPSIS</h2>
<p>sbuild-qemu-create [-h] [--arch=ARCH] [--install-packages=INSTALL_PACKAGES] [--extra-deb=EXTRA_DEB] [--components=COMPONENTS] [--skel=SKEL] [--authorized-keys=FILE] [--size=SIZE] [-o=OUT_FILE] [--noexec] [RELEASE] [MIRROR]</p><p>Build an image for use with sbuild-qemu and autopkgtest. RELEASE will be debootstrapped from MIRROR. This mirror will also be used for the sources.list file within the VM. See MIRROR below.</p><p>Note that sbuild-qemu-create is just a simple wrapper around autopkgtest-build-qemu(1) that automates a few additional steps commonly performed for package-building images.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--arch</b>=ARCH</dt> 
<dd>Architecture to use. Default is the host architecture. Currently supported architectures are: amd64, arm64, armhf, i386, ppc64el.</dd> 
<dt><b>--install-packages</b>=INSTALL_PACKAGES</dt> 
<dd>Comma-separated list of additional packages to install using <b>apt-get install</b> from within the image.</dd> 
<dt><b>--extra-deb</b>=EXTRA_DEB</dt> 
<dd>Package file (.deb) from the local filesystem to install. Can be specified more than once.</dd> 
<dt><b>--components</b>=COMPONENTS</dt> 
<dd>Comma-separated list of components to use with <i>sources.list</i> entries. Default: main.</dd> 
<dt><b>--skel</b>=SKEL</dt> 
<dd>Skeleton directory to use for <i>/root</i>.</dd> 
<dt><b>--authorized-keys</b>=FILE</dt> 
<dd>Install this file as <i>/root/.ssh/authorized_keys</i> within the guest. This will automatically install the <b>openssh-server</b> package. This supersedes any copying of this file by the --skel option.</dd> 
<dt><b>--size</b>=SIZE</dt> 
<dd>Image size to use. Note that the images will be created in qcow2 format, so they won't consume that space right away. Default: 10G.</dd> 
<dt><b>-o</b>=OUT_FILE, <b>--out-file</b>=OUT_FILE</dt> 
<dd>Output filename. If not supplied, then DIST-autopkgtest-ARCH.img will be used.</dd> 
<dt><b>--noexec</b></dt> 
<dd>Don't actually do anything. Just print the autopkgtest-build-qemu(1) command string that would be executed, and then exit.</dd> 
<dt><b>--boot</b>=auto,bios,efi,ieee1275,none</dt> 
<dd>How the image should boot. Default is BIOS on amd64 and i386, EFI on arm64 and armhf, and IEEE1275 on ppc64el.</dd>
</dl> <h2>MIRROR</h2>
<p>It is <b>highly recommended</b> that you use an APT cache, like approx(8) or apt-cacher-ng(8), on the <b>local</b> machine (so that the VM can access that cache without much hassle) as a mirror. This will dramatically speed up the package build process. On the author's local machine, installing the build dependencies of even larger packages takes only a few seconds.</p>
<p>If you use a local cache, then ensure that the mirror is accessible from within the guest. Using <i>http://localhost:9999/debian</i> or similar will successfully build the image, but APT will fail within the running VM, because to the VM, ``localhost'' is something else. An easy workaround is to use an IP address instead, for example <i>http://192.168.0.123:9999/debian</i>, assuming the host system has the IP 192.168.0.123.</p> <h2>SPECIAL CASES</h2>
<p>If <b>RELEASE</b> is <b>experimental</b>, <i>sources.list</i> will contain entries for both <b>experimental</b> and <b>unstable</b>.</p>
<p>If <b>RELEASE</b> ends with <b>-backports</b>, <i>sources.list</i> will contain entries for both <b>RELEASE</b> and for the distribution it is based upon. In other words, specifying <i>bullseye-backports</i> will also add an entry for <i>bullseye</i>.</p> <h2>SHARING FILES</h2>
<p>Among other things, autopkgtest-virt-qemu(1) has built-in support for sharing a directory on the host with the guest, so no further configuration should be necessary when accessing the VM using autopkgtest.</p>
<p>In additon to that, a mount point for a 9p filesystem is added to the VM's <i>/etc/fstab</i>. This is for cases where the VM is launched via QEMU directly, rather than going through autopkgtest-virt-qemu.</p>
<p>To share a directory on the host with the VM, QEMU should be started with the following additional options:</p>
<p><b> -virtfs local,path=/path/to/host/dir,id=sbuild-qemu,mount_tag=sbuild-qemu,security_model=none</b></p> <h2>TTY GEOMETRY</h2>
<p>sbuild-qemu-creates a file <i>/etc/profile.d/sbuild-qemu-terminal-settings.sh</i> within the VM. This file reads terminal column and row geometry passed on through from the host, and sets the geometry within the guest using <a href="/docs/linux/man/1-stty/">stty</a>(1).</p> <h2>EXAMPLES</h2>
<p><b>$ sudo sbuild-qemu-create unstable http://deb.debian.org/debian</b></p>
<p>This will create an image <b>unstable-autopkgtest-amd64.img</b> (assuming that the host architecture is amd64) with the unstable distribution.</p>
<p><b>$ sudo sbuild-qemu-create bullseye-backports http://deb.debian.org/debian</b></p>
<p>This will create an image <b>bullseye-backports-autopkgtest-amd64.img</b>, with <i>sources.list</i> entries for both bullseye and bullseye-backports.</p>
<p><b>$ sudo sbuild-qemu-create --skel DIR unstable http://deb.debian.org/debian</b></p>
<p>The files in <b>DIR</b> will be copied into /root (that is, root's $HOME). This can be used, for example, to copy an <b>.ssh/authorized_keys</b> file, so that one can connect to the running image using SSH (assuming openssh-server is installed).</p>
<p><b>$ sudo sbuild-qemu-create --install-packages openssh-server unstable http://deb.debian.org/debian</b></p>
<p>This would install openssh-server. The package will be downloaded in the target environment using 'apt-get'.</p>
<p>A popular package to pre-install this way would be <b>debhelper</b>, as it is a build dependency of the vast majority of Debian packages.</p>
<p><b>$ sudo sbuild-qemu-create --extra-deb FOO.deb unstable http://deb.debian.org/debian</b></p>
<p>This would install the package <b>FOO.deb</b> from the local filesystem. Useful, for example, to install additional keyring packages.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2022 Christian Kastner &lt;ckk@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>sbuild-qemu</b>(1), <b>sbuild-qemu-update</b>(1).</p>
