---
title: "kmod(8)"
name: "kmod"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kmod/"
description: "kmod – Program to manage Linux Kernel modules"
---

<p>kmod – Program to manage Linux Kernel modules</p> <h2>SYNOPSIS</h2>
<pre><code>kmod [OPTIONS...] [COMMAND]
    [COMMAND_OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>kmod</b> is a multi-call binary which implements the programs used to control Linux Kernel modules. Most users will only run it using its other names.</p> <h2>OPTIONS</h2>
<p><b>-V</b>, <b>--version</b></p>
<p>Show the program version and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show the help message.</p> <h2>COMMANDS</h2>
<p><b>help</b></p>
<p>Show the help message.</p>
<p><b>list</b></p>
<p>List the currently loaded modules.</p>
<p><b>static-nodes</b></p>
<p>Output the static device nodes information provided by the modules of the currently running kernel version.</p> <h2>COPYRIGHT</h2>
<p>This manual page originally Copyright 2014, Marco d'Itri.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-rmmod/">rmmod</a></b>(8), <b><a href="/docs/linux/man/8-insmod/">insmod</a></b>(8), <b><a href="/docs/linux/man/8-modinfo/">modinfo</a></b>(8), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b><a href="/docs/linux/man/8-depmod/">depmod</a></b>(8)</p> <h2>BUGS</h2>
<p>Please direct any bug reports to kmod's issue tracker at https://github.com/kmod-project/kmod/issues/ alongside with version used, steps to reproduce the problem and the expected outcome.</p> <h2>AUTHOR</h2>
<p><b>kmod</b> project was started by Lucas De Marchi as a drop-in replacement to module-init-tools that was maintained by Jon Masters, adding a library (libkmod) and additional features.</p>
<p>Numerous contributions have come from the linux-modules mailing list &lt;linux-modules@vger.kernel.org&gt; and Github. If you have a clone of kmod.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p>
<p><b>Lucas De Marchi</b> &lt;lucas.de.marchi@gmail.com&gt; is the current maintainer of the project.</p>
