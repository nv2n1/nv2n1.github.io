---
title: "modinfo(8)"
name: "modinfo"
section: "8"
letter: "m"
url: "/docs/linux/man/8-modinfo/"
description: "modinfo – Show information about a Linux Kernel module"
---

<p>modinfo – Show information about a Linux Kernel module</p> <h2>SYNOPSIS</h2>
<p>modinfo [-0] [-F field] [-k kernel] [modulename|filename...]</p><p>modinfo -V</p><p>modinfo -h</p><h2>DESCRIPTION</h2>
<p><b>modinfo</b> extracts information from the Linux Kernel modules given on the command line. If the module name is not a filename, then the /lib/modules/ <i>version</i> directory is searched, as is also done by <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8) when loading kernel modules.</p>
<p><b>modinfo</b> by default lists each attribute of the module in form <i>fieldname</i> : <i>value</i>, for easy reading. The filename is listed the same way (although it's not really an attribute).</p>
<p>This version of <b>modinfo</b> can understand modules of any Linux Kernel architecture.</p> <h2>OPTIONS</h2>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the <b>modinfo</b> version.</p>
<p><b>-F</b> <i>field</i>, <b>--field</b>=<i>field</i></p>
<p>Only print this <i>field</i> value, one per line. This is most useful for scripts. Field names are case-insensitive. Common fields (which may not be in every module) include author, description, license, parm, depends, and alias. There are often multiple parm, alias and depends fields. The special <i>field</i> filename lists the filename of the module.</p>
<p><b>-b</b> <i>basedir</i>, <b>--basedir</b>=<i>basedir</i></p>
<p>Root directory for modules, / by default.</p>
<p><b>-k</b> <i>kernel</i></p>
<p>Provide information about a kernel other than the running one. This is particularly useful for distributions needing to extract information from a newly installed (but not yet running) set of kernel modules. For example, you wish to find which firmware files are needed by various modules in a new kernel for which you must make an initrd/initramfs image prior to booting.</p>
<p><b>-0</b>, <b>--null</b></p>
<p>Use the ASCII zero character to separate <i>field</i> values, instead of a new line. This is useful for scripts, since a new line can theoretically appear inside a <i>field</i>.</p>
<p><b>-a</b> <b>--author</b>, <b>-d</b> <b>--description</b>, <b>-l</b> <b>--license</b>, <b>-p</b> <b>--parameters</b>, <b>-n</b> <b>--filename</b></p>
<p>These are shortcuts for the <b>--field</b> flag's author, description, license, parm and filename arguments, to ease the transition from the old modutils <b>modinfo</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help message and exit.</p> <h2>COPYRIGHT</h2>
<p>This manual page originally Copyright 2003, Rusty Russell, IBM Corporation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8)</p> <h2>BUGS</h2>
<p>Please direct any bug reports to kmod's issue tracker at https://github.com/kmod-project/kmod/issues/ alongside with version used, steps to reproduce the problem and the expected outcome.</p> <h2>AUTHORS</h2>
<p>Numerous contributions have come from the linux-modules mailing list &lt;linux-modules@vger.kernel.org&gt; and Github. If you have a clone of kmod.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p>
<p><b>Lucas De Marchi</b> &lt;lucas.de.marchi@gmail.com&gt; is the current maintainer of the project.</p>
