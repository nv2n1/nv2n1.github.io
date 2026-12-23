---

title: "kpsereadlink(1)"
name: "kpsereadlink"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpsereadlink/"
description: "kpsereadlink – print contents of symbolic link"
---

<p>kpsereadlink – print contents of symbolic link</p> <h2>SYNOPSIS</h2>
<pre><code>kpsereadlink file</code></pre><h2>DESCRIPTION</h2>
<p>If <i>file</i> is a symbolic link, print its contents (what it links to), and exit successfully. Exit with a failure otherwise.</p>
<p>On systems that do not support symbolic links, <b>kpsereadlink</b> will always fail.</p> <h2>OPTIONS</h2>
<p><b>kpsereadlink</b> accepts the following options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2)</p>
