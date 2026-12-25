---
title: "rmmod(8)"
name: "rmmod"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rmmod/"
description: "rmmod – Simple program to remove a module from the Linux Kernel"
---

<p>rmmod – Simple program to remove a module from the Linux Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>rmmod [OPTIONS] [list of modulenames]</code></pre><h2>DESCRIPTION</h2>
<p><b>rmmod</b> is a trivial program to remove a module or a list of modules from the kernel (when module unloading support is provided). Most users will want to use <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8) with the <b>-r</b> option instead since it removes unused dependent modules as well.</p>
<p>When a list of modules is provided, the program will process them one at a time. If a module is not found, <b>rmmod</b> will immediately exit with an error code. Should the module removal fail, the program will log an error AND continue with the next module. This behaviour is NOT controlled by the <b>--force</b> option.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b></p>
<p>This option can be extremely dangerous: it has no effect unless CONFIG_MODULE_FORCE_UNLOAD was set when the kernel was compiled. With this option, you can remove modules which are being used, or which are not designed to be removed, or have been marked as unsafe (see <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8)).</p>
<p><b>-s</b>, <b>--syslog</b></p>
<p>Send errors to syslog instead of standard error.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print messages about what the program is doing. Usually <b>rmmod</b> prints messages only if something goes wrong.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version of program and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help message and exit.</p> <h2>COPYRIGHT</h2>
<p>This manual page originally Copyright 2002, Rusty Russell, IBM Corporation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b><a href="/docs/linux/man/8-insmod/">insmod</a></b>(8), <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-modinfo/">modinfo</a></b>(8), <b><a href="/docs/linux/man/8-depmod/">depmod</a></b>(8)</p> <h2>BUGS</h2>
<p>Please direct any bug reports to kmod's issue tracker at https://github.com/kmod-project/kmod/issues/ alongside with version used, steps to reproduce the problem and the expected outcome.</p> <h2>AUTHORS</h2>
<p>Numerous contributions have come from the linux-modules mailing list &lt;linux-modules@vger.kernel.org&gt; and Github. If you have a clone of kmod.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p>
<p><b>Lucas De Marchi</b> &lt;lucas.de.marchi@gmail.com&gt; is the current maintainer of the project.</p>
