---

title: "e2ln(1)"
name: "e2ln"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2ln/"
description: "e2ln – create hard links on an ext2 filesystem"
---

<p>e2ln – create hard links on an ext2 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2ln [options] source destination</code></pre><h2>DESCRIPTION</h2>
<p>The <b>e2ln</b> command is used to create hard links on an ext2 filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force the operation to remove any existing files.</dd> 
<dt><b>-s</b></dt> 
<dd>Create a symlink.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl>
<p>Note: creating symlinks is not operational at this time.</p> <h2>EXAMPLES</h2>
<p>This will remove `/data/process_status` if it exists and isn't already a hard link to `/data/info/status`.</p>
<p> <br/> e2ln -vf /dev/hdb1:/data/info/status /data/process_status</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
