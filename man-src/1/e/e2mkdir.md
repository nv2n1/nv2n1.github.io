---

title: "e2mkdir(1)"
name: "e2mkdir"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2mkdir/"
description: "e2mkdir – creates a directory on an ext2 filesystem"
---

<p>e2mkdir – creates a directory on an ext2 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2mkdir [options] directory...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>e2mkdir</b> command creates directories on an ext2 filesystem. It behaves similar to `mkdir -p'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-G <i>gid</i></b></dt> 
<dd>Set the default group to gid.</dd> 
<dt><b>-O <i>uid</i></b></dt> 
<dd>Set the default file owner to uid.</dd> 
<dt><b>-P <i>mode</i></b></dt> 
<dd>Set the file permissions (ie 755, 666).</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h3>Note</h3>
<p>This program expects to have a full ext2 file specification for each argument.</p> <h2>EXAMPLES</h2>
<p>This creates the directory `/boot/grub` with on `boot.img` with the current user and group ids:</p>
<p> <br/> e2mkdir boot.img:/boot/grub</p>
<p>To override the default ownership and permissions:</p>
<p> <br/> e2mkdir -O 100 -P 700 /dev/hdb1:/data/backup</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1), <b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
