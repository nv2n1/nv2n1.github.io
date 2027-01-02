---
title: "sbuild-qemu-boot(1)"
name: "sbuild-qemu-boot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-qemu-boot/"
description: "sbuild-qemu-boot – Boot a VM using a QEMU image"
---

<p>sbuild-qemu-boot – Boot a VM using a QEMU image</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-qemu-boot [-h] [--read-write] [--snapshot] [--shared-dir] [--arch=ARCH] [--ram-size=MiB] [--cpus=CPUs] [--ssh-port=PORT] [--noexec] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-qemu-boot</b> boots a QEMU VM using <b>IMAGE</b> into a console. The image is in read-only mode by default, as the goal is to support experimentation.</p>
<p>The architecture is auto-guessed by stripping any file suffix and then splitting the image name on dashes ``-'', and finally by looking for a Debian architecture name. <i>sid-amd64.img</i>, <i>amd64-temporary.image</i> or even just <i>amd64</i> would all be assumed to be amd64 images, but not <i>amd64.rebuild-tests.img</i>. If this guesses wrong, use the <b>--arch</b> option.</p>
<p>Note that you might need to invoke <a href="/docs/linux/man/1-stty/">stty</a>(1) within the VM to match your host terminal's settings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--read-write</b></dt> 
<dd>Write changes back to the image, instead of using the image in read-only mode.</dd> 
<dt><b>--snapshot</b></dt> 
<dd>Create a snapshot of the image before changing it. Useful for reproducibility purposes. Ignored if the image is not booted in read-write mode, which is the default.</dd> 
<dt><b>--shared-dir</b></dt> 
<dd>Share this directory on the host with the guest. This will only work when the image was created with sbuild-qemu-create(1).</dd> 
<dt><b>--arch</b>=ARCH</dt> 
<dd>Architecture to use (instead of attempting to auto-guess).</dd> 
<dt><b>--ram-size</b>=MiB</dt> 
<dd>VM memory size in MB. Default: 2048</dd> 
<dt><b>--cpus</b>=CPUs</dt> 
<dd>VM CPU count. Default: 2</dd> 
<dt><b>--ssh-port</b>=PORT</dt> 
<dd>Forward local port PORT to port 22 within the guest. Package <b>openssh-server</b> must be installed within the guest for this to be useful.</dd> 
<dt><b>--boot</b>=auto,bios,efi,ieee1275,none</dt> 
<dd>How to boot the image. Default is BIOS on amd64 and i386, EFI on arm64 and armhf, and IEEE1275 on ppc64el.</dd> 
<dt><b>--noexec</b></dt> 
<dd>Don't actually do anything. Just print the command string that would be executed, and then exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>$ sbuild-qemu-boot --shared-dir /tmp/foo unstable-autopkgtest-amd64.img</b></p>
<p>This will update the image <b>unstable-autopkgtest-amd64.img</b> in the current directory. If no such file exists there, then <b>$IMAGEDIR/unstable-autopkgtest-amd64.img</b> is tried.</p> <h2>ENVIRONMENT</h2>
<p>If <b>$IMAGEDIR</b> is unset, then <i>~/.cache/sbuild</i> is used.</p> <h2>COPYRIGHT</h2>
<pre>Copyright © 2020-2022 Christian Kastner &lt;ckk@debian.org&gt;</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>sbuild-qemu</b>(1), <b>sbuild-qemu-create</b>(1).</p>
