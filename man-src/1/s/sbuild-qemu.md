---
title: "sbuild-qemu(1)"
name: "sbuild-qemu"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-qemu/"
description: "sbuild-qemu – sbuild using QEMU images"
---

<p>sbuild-qemu – sbuild using QEMU images</p> <h2>SYNOPSIS</h2>
<p>sbuild-qemu [-h] [--image=IMAGE] [--ram-size=MiB] [--cpus=CPUs] [--overlay-dir=OVERLAY_DIR] [--noexec] [--autopkgtest-debug] [&lt;sbuild-options&gt;]</p><p>Build Debian packages with sbuild using QEMU images, by using sbuild's --chroot-mode=autopkgtest.</p><p>All options other than the ones described below are passed on through to sbuild(1), though the options --dist, --arch and --build are peeked at when looking for images. The image will be started in -snapshot mode, so the image is never modified. Multiple processes can use the same image concurrently.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--image</b>=IMAGE</dt> 
<dd>QEMU image file to use for building. If not specified, sbuild-qemu will look for an image with the name <b>DIST-autopkgtest-ARCH.img</b>, where DIST is taken from <b>--dist</b> if present, and ARCH is taken from <b>--arch</b> or <b>--build</b> if present. Otherwise, DIST defaults to 'unstable', and ARCH to the host architecture. sbuild-qemu will first look in the current directory for such an image, and then in the directory <b>$IMAGEDIR</b>. A suitable image can be created with sbuild-qemu-create(1).</dd> 
<dt><b>--ram-size</b>=MiB</dt> 
<dd>VM memory size in MB. Default: 2048</dd> 
<dt><b>--cpus</b>=CPUs</dt> 
<dd>VM CPU count. Default: 2</dd> 
<dt><b>--overlay-dir</b>=OVERLAY_DIR</dt> 
<dd>Directory for the temporary image overlay instead of autopkgtest's default of <i>/tmp</i> (or $TMPDIR).</dd> 
<dt><b>--noexec</b></dt> 
<dd>Don't actually do anything. Just print the sbuild(1) command string that would be executed, and then exit.</dd> 
<dt><b>--autopkgtest-debug</b></dt> 
<dd>Enable debug output for the autopkgtest-virt-qemu(1) driver.</dd> 
<dt><b>--boot</b>=auto,bios,efi,ieee1275,none</dt> 
<dd>How to boot the image. Default is BIOS on amd64 and i386, EFI on arm64 and armhf, and IEEE1275 on ppc64el.</dd>
</dl> <h2>CONSIDERATIONS</h2>
<p>Using a fast temporary image overlay is key to faster build times. An overlay created on a <i>tmpfs</i> would be ideal, and can speed up I/O by an order of magnitude, compared to a slow HDD. If <i>/tmp</i> or <i>$TMPDIR</i> are mountpoints for a tmpfs, then all should be fine by default.</p>
<p>However, tmpfs filesystems are backed by memory and swap on the host, so a build needing substantial disk space in the VM may fail. If this happens, the --overlay-dir option should be used to point to a host directory with more available disk space. Note that the base image itself must have been created with a suitable size, see the <b>--size</b> option to sbuild-qemu-create(1).</p> <h2>LIMITATIONS</h2>
<p>Due to the nature of sbuild's <b>--chroot-mode=autopkgtest</b>, not all sbuild options are supported yet. In particular, getting an interactive shell, for example using <b>--build-failed-command</b> is <b>NOT</b> possible. However, there are other ways to access the build environment (see below).</p> <h2>VM ACCESS</h2>
<p>sbuild's <b>--chroot-mode=autopkgtest</b> uses autopkgtest-virt-qemu under the hood, so you will find an SSH shell on port 10022 (or the first free port after that) if, and only if, the openssh-server package is installed in the VM.</p>
<p>As a further consequence of this chroot mode, what is stated in autopkgtest-virt-qemu(1) generally also holds here.</p> <h2>EXAMPLES</h2>
<p><b>$ sbuild-qemu -d unstable -s --arch-all FOO.dsc</b></p>
<p>This will build the package <b>FOO.dsc</b> using <b>unstable</b> as the Distribution in the generated .changes file.</p>
<p>Because the <b>--image</b> option was not specified, an image with the name <b>unstable-autopkgtest-amd64.img</b> will be looked for first in the current directory, and then in <b>$IMAGEDIR</b><i>.</i></p>
<p>The <b>-s</b> and <b>--arch-all</b> aren't known to sbuild-qemu, and are therefore will be passed on through to sbuild for it to use.</p> <h2>ENVIRONMENT</h2>
<p><b>$IMAGEDIR</b> defaults to <i>~/.cache/sbuild</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2022 Christian Kastner &lt;ckk@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>sbuild-qemu-create</b>(1), <b>sbuild-qemu-update</b>(1).</p>
