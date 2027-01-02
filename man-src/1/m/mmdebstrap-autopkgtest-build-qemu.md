---
title: "mmdebstrap-autopkgtest-build-qemu(1)"
name: "mmdebstrap-autopkgtest-build-qemu"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmdebstrap-autopkgtest-build-qemu/"
description: "mmdebstrap-autopkgtest-build-qemu – autopkgtest-build-qemu without vmdb2 but mmdebstrap and EFI boot"
---

<p>mmdebstrap-autopkgtest-build-qemu – autopkgtest-build-qemu without vmdb2 but mmdebstrap and EFI boot</p> <h2>SYNOPSIS</h2>
<pre><code>mmdebstrap-autopkgtest-build-qemu [OPTIONS] --boot=efi RELEASE IMAGE</code></pre><h2>DESCRIPTION</h2>
<p><b>mmdebstrap-autopkgtest-build-qemu</b> is a mostly compatible drop-in replacement for <b>autopkgtest-build-qemu</b>(1) with two main differences: Firstly, it uses <b>mmdebstrap</b>(1) instead of <b>vmdb2</b>(1) and thus is able to create QEMU disk images without requiring superuser privileges and with bit-by-bit reproducible output. Secondly, it uses <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7) and thus only supports booting via EFI. For architectures for which <b>autopkgtest-virt-qemu</b>(1) does not default to EFI booting you must pass <b>--boot=efi</b> when invoking the autopkgtest virt backend.</p> <h2>POSITIONAL PARAMETERS</h2>
<dl> 
<dt><i>RELEASE</i></dt> 
<dd>The release to download from the <i>MIRROR</i>. This parameter is required.</dd> 
<dt><i>IMAGE</i></dt> 
<dd>The file to write, in raw format. This parameter is required.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mirror</b>=<i>MIRROR</i></dt> 
<dd>Specify which distribution to install. It defaults to http://deb.debian.org/debian (i.e. Debian), but you can pass a mirror of any Debian derivative.</dd> 
<dt><b>--architecture</b>=<i>ARCHITECTURE</i></dt> 
<dd>Set the architecture for the virtual machine image, specified as a <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) architecture. If omitted, the host architecture is assumed. <p><b>--arch</b>=<i>ARCH</i> is an alias for this option.</p> </dd> 
<dt><b>--script</b>=<i>SCRIPT</i></dt> 
<dd>Specifies a user script that will be called with the root filesystem of the image as its first parameter. This script can them make any necesssary modifications to the root filesystem. <p>The script must be a POSIX shell script, and should not depend on bash-specific features. This script will be executed inside a <b><a href="/docs/linux/man/1-chroot/">chroot</a></b>(1) call in the virtual machine root filesystem.</p> </dd> 
<dt><b>--size</b>=<i>SIZE</i></dt> 
<dd>Specifies the image size for the virtual machine, defaulting to 25G.</dd> 
<dt><b>--apt-proxy</b>=<i>PROXY</i></dt> 
<dd>Specify an apt proxy to use in the virtual machine. By default, if you have an apt proxy configured on the host, the virtual machine will automatically use this, otherwise there is no default.</dd> 
<dt><b>--boot</b>=<b>efi</b>, <b>--efi</b></dt> 
<dd>Select the way the generated image will expect to be booted. Unless you explicitly select --boot=efi, operation will fail.</dd> 
<dt><b>--keyring</b>=<i>KEYRING</i></dt> 
<dd>Passes an additional <b>--keyring</b> parameter to <b>mmdebstrap</b>.</dd> 
<dt><b>--sshkey</b>=<i>sshkey</i></dt> 
<dd>Install the given ssh public key file into the virtual machine image for the root user. This option also causes the ssh server to be installed. By default, no key or server is installed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Make sure, that <i>/path/to/debian-unstable.img</i> is a path that the unshared user has access to. This can be done by ensuring world-execute permissions on all path components or by creating the image in a world-readable directory like /tmp before copying it into its final location.</p>

<pre>    $ mmdebstrap-autopkgtest-build-qemu --boot=efi --arch=amd64 unstable /path/to/debian-unstable.img
    [...]
    $ autopkgtest mypackage -- qemu --boot=efi --dpkg-architecture=amd64 /path/to/debian-unstable.img
</pre>
<p>Make sure to add <b>--boot=efi</b> to both the <b>mmdebstrap-autopkgtest-build-qemu</b> as well as the <b>autopkgtest-virt-qemu</b> invocation.</p>
<p>Create bit-by-bit reproducible images from a given snapshot.d.o timestamp.</p>

<pre>    SOURCE_DATE_EPOCH=1612543740 mmdebstrap-autopkgtest-build-qemu --boot=efi \
        --mirror=http://snapshot.debian.org/archive/debian/20210205T164900Z/ \
        unstable /path/to/debian-unstable.img
</pre> <h2>SEE ALSO</h2>
<p><b>autopkgtest-build-qemu</b>(1), <b>autopkgtest-virt-qemu</b>(1), <b>mmdebstrap</b>(1), <b>autopkgtest</b>(1)</p>
