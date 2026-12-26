---

title: "linux-version(1)"
name: "linux-version"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linux-version/"
description: "linux-version – operate on Linux kernel version strings"
---

<p>linux-version – operate on Linux kernel version strings</p> <h2>SYNOPSIS</h2>
<p>linux-version compare KERNEL-VER-1 OP KERNEL-VER-2</p><p>linux-version sort [--reverse] [KERNEL-VER-1 KERNEL-VER-2 ...]</p><p>linux-version list [--paths]</p><h2>DESCRIPTION</h2>
<p><b>linux-version</b> operates on Linux kernel version strings as reported by <b>uname -r</b> and used in file and directory names. These version strings do not follow the same rules as Debian package version strings and should not be compared as such or as arbitrary strings.</p>
<dl> 
<dt><b>compare</b><i> KERNEL-VER-1 OP KERNEL-VER-2</i></dt> 
<dd>Compare version strings, where <i>OP</i> is a binary operator. <b>linux-version</b> returns success (zero result) if the specified condition is satisfied, and failure (nonzero result) otherwise. The valid operators are: <b>lt le eq ne ge gt</b></dd> 
<dt><b>sort</b> [<b>--reverse</b>] [<i>KERNEL-VER-1 KERNEL-VER-2</i> ...]</dt> 
<dd>Sort the given version strings and print them in order from lowest to highest. If the <b>--reverse</b> option is used, print them in order from highest to lowest.</dd>
</dl> <p>If no version strings are given as arguments, the version strings will instead be read from standard input, one per line. They may be suffixed by arbitrary text after a space, which will be included in the output. This means that, for example:</p>

<pre>linux-version list --paths | linux-version sort --reverse
</pre>
<p>will list the installed versions and corresponding paths in order from highest to lowest version.</p> <dl> 
<dt><b>list</b> [<b>--paths</b>]</dt> 
<dd>List kernel versions installed in the customary location. If the <b>--paths</b> option, show the corresponding path for each version.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>linux-version</b> and this manual page were written by Ben Hutchings as part of the Debian <b>linux-base</b> package.</p>
