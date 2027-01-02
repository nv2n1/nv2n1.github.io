---
title: "qemu-microblazeel(1)"
name: "qemu-microblazeel"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qemu-microblazeel/"
description: "qemu-user – QEMU User Emulator (static version)"
---

<p>qemu-user - QEMU User Emulator (static version)</p> <h2>SYNOPSIS</h2>
<pre><code>qemu-user.RI [ options ] program [program-arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>qemu-useremulator can run binaries for other architectures but with the same operating</b> system as the current one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print this help.</dd> 
<dt><b>-g</b> <i>&lt;port&gt;</i></dt> 
<dd>Wait gdb connection to port <i>port</i>.</dd> 
<dt><b>-L</b> <i>&lt;path&gt;</i></dt> 
<dd>Set the elf interpreter prefix (default=<i>/etc/qemu-binfmt/%M</i>).</dd> 
<dt><b>-s</b> <i>&lt;size&gt;</i></dt> 
<dd>Set the stack size in bytes (default=<i>524288</i>).</dd> 
<dt><b>-d</b> <i>&lt;options&gt;</i></dt> 
<dd>Activate log (logfile=<i>/tmp/qemu.log</i>)</dd> 
<dt><b>-p</b> <i>&lt;pagesize&gt;</i></dt> 
<dd>Set the host page size to 'pagesize'.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu-system/">qemu-system</a></b>(1) (in qemu-system-common package).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Guillem Jover &lt;guillem@debian.org&gt;.</p>
