---
title: "insmod(8)"
name: "insmod"
section: "8"
letter: "i"
url: "/docs/linux/man/8-insmod/"
description: "insmod – Simple program to insert a module into the Linux Kernel"
---

<p>insmod – Simple program to insert a module into the Linux Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>insmod [OPTIONS] [filename]
    [module options]</code></pre><h2>DESCRIPTION</h2>
<p><b>insmod</b> is a trivial program to insert a module into the kernel. Most users will want to use <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8) instead, which is more clever and can handle module dependencies.</p>
<p>Only the most general of error messages are reported: as the work of trying to link the module is now done inside the kernel, the <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) usually gives more information about errors.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b></p>
<p>This option can be extremely dangerous: it tells the kernel to ignore the module version and vermagic fields when loading. With this option, you can load modules build locally or by third parties, although this can lead to memory corruption, system crashes and data loss.</p>
<p><b>-s</b>, <b>--syslog</b></p>
<p>Send errors to syslog instead of standard error.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print messages about what the program is doing. Usually <b>insmod</b> prints messages only if something goes wrong.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version of program and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help message and exit.</p> <h2>COPYRIGHT</h2>
<p>This manual page originally Copyright 2002, Rusty Russell, IBM Corporation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b><a href="/docs/linux/man/8-rmmod/">rmmod</a></b>(8), <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-modinfo/">modinfo</a></b>(8), <b><a href="/docs/linux/man/8-depmod/">depmod</a></b>(8)</p> <h2>BUGS</h2>
<p>Please direct any bug reports to kmod's issue tracker at https://github.com/kmod-project/kmod/issues/ alongside with version used, steps to reproduce the problem and the expected outcome.</p> <h2>AUTHORS</h2>
<p>Numerous contributions have come from the linux-modules mailing list &lt;linux-modules@vger.kernel.org&gt; and Github. If you have a clone of kmod.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p>
<p><b>Lucas De Marchi</b> &lt;lucas.de.marchi@gmail.com&gt; is the current maintainer of the project.</p>
