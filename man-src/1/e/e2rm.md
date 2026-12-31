---

title: "e2rm(1)"
name: "e2rm"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2rm/"
description: "e2rm – removes files and directories on an ext2 filesystem"
---

<p>e2rm – removes files and directories on an ext2 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2rm [options] files...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>e2rm</b> command removes files and directories on an ext2 filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Recursively delete files if a directory name is given.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h3>Note</h3>
<p>This program expects to have a full ext2 file specification for each argument.</p> <h2>EXAMPLES</h2>
<p>Remove a file</p>
<p> <br/> e2rm -v boot.img:/boot/grub/grub.c1 /boot/grub/grub.c2</p>
<p>Remove a directory and all the files</p>
<p> <br/> e2rm -r boot.img:/boot/grub</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
