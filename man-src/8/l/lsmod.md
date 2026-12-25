---
title: "lsmod(8)"
name: "lsmod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsmod/"
description: "lsmod – Show the status of modules in the Linux Kernel"
---

<p>lsmod – Show the status of modules in the Linux Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>lsmod [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsmod</b> is a trivial program which nicely formats the contents of the <i>/proc/modules</i>, showing what kernel modules are currently loaded.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--syslog</b></p>
<p>Send errors to syslog instead of standard error.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print messages about what the program is doing. Usually <b>lsmod</b> prints messages only if something goes wrong.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version of program and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help message and exit.</p> <h2>COPYRIGHT</h2>
<p>This manual page originally Copyright 2002, Rusty Russell, IBM Corporation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-insmod/">insmod</a></b>(8), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b><a href="/docs/linux/man/8-modinfo/">modinfo</a></b>(8), <b><a href="/docs/linux/man/8-depmod/">depmod</a></b>(8)</p> <h2>BUGS</h2>
<p>Please direct any bug reports to kmod's issue tracker at https://github.com/kmod-project/kmod/issues/ alongside with version used, steps to reproduce the problem and the expected outcome.</p> <h2>AUTHORS</h2>
<p>Numerous contributions have come from the linux-modules mailing list &lt;linux-modules@vger.kernel.org&gt; and Github. If you have a clone of kmod.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p>
<p><b>Lucas De Marchi</b> &lt;lucas.de.marchi@gmail.com&gt; is the current maintainer of the project.</p>
