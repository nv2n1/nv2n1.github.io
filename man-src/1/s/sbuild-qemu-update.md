---
title: "sbuild-qemu-update(1)"
name: "sbuild-qemu-update"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-qemu-update/"
description: "sbuild-qemu-update – sbuild-update analog for QEMU images"
---

<p>sbuild-qemu-update – sbuild-update analog for QEMU images</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-qemu-update [-h] [--snapshot] [--arch=ARCH] [--noexec] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-qemu-update</b> boots a QEMU VM using <b>IMAGE</b> and then runs <b>apt-get</b> in it, performing <b>update</b>, <b>dist-upgrade</b>, <b>clean</b> and <b>autoremove</b>. It can optionally create a snapshot before updating.</p>
<p>The architecture is auto-guessed by stripping any file suffix and then splitting the image name on dashes ``-'', and finally by looking for a Debian architecture name. <i>sid-amd64.img</i>, <i>amd64-temporary.image</i> or even just <i>amd64</i> would all be assumed to be amd64 images, but not <i>amd64.rebuild-tests.img</i>. If this guesses wrong, use the <b>--arch</b> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--snapshot</b></dt> 
<dd>Create a snapshot of the image before changing it. Useful for reproducibility purposes.</dd> 
<dt><b>--arch</b>=ARCH</dt> 
<dd>Architecture to use (instead of attempting to auto-guess).</dd> 
<dt><b>--timeout</b>=SECS</dt> 
<dd>Maximum time to wait for command to finish with expected result. Mostly relevant for foreign architectures, where <b>apt-get update</b> can take quite a while. Default: 600s.</dd> 
<dt><b>--noexec</b></dt> 
<dd>Don't actually do anything. Just print the command string that would be executed, and then exit.</dd> 
<dt><b>--boot</b>=auto,bios,efi,ieee1275,none</dt> 
<dd>How to boot the image. Default is BIOS on amd64 and i386, EFI on arm64 and armhf, and IEEE1275 on ppc64el.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>$ sbuild-qemu-update unstable-autopkgtest-amd64.img</b></p>
<p>This will update the image <b>unstable-autopkgtest-amd64.img</b> in the current directory. If no such file exists there, then <b>$IMAGEDIR/unstable-autopkgtest-amd64.img</b> is tried.</p> <h2>ENVIRONMENT</h2>
<p>If <b>$IMAGEDIR</b> is unset, then <i>~/.cache/sbuild</i> is used.</p> <h2>COPYRIGHT</h2>
<pre>Copyright © 2020-2022 Christian Kastner &lt;ckk@debian.org&gt;</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>sbuild-qemu</b>(1), <b>sbuild-qemu-create</b>(1).</p>
