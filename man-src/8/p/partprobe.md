---
title: "partprobe(8)"
name: "partprobe"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partprobe/"
description: "partprobe – inform the OS of partition table changes"
---

<p>partprobe – inform the OS of partition table changes</p> <h2>SYNOPSIS</h2>
<pre><code>partprobe [-d] [-s] [devices...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>partprobe</b> command.</p>
<p><b>partprobe</b> is a program that informs the operating system kernel of partition table changes.</p> <h2>OPTIONS</h2>
<p>This program uses short UNIX style options.</p>
<dl> 
<dt><b>-d, --dry-run</b></dt> 
<dd>Don't update the kernel.</dd> 
<dt><b>-s, --summary</b></dt> 
<dd>Show a summary of devices and their partitions.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-parted@gnu.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-parted/">parted</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Timshel Knoll &lt;timshel@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
