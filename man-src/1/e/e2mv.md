---

title: "e2mv(1)"
name: "e2mv"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2mv/"
description: "e2mv – moves or renames files on an ext2fs filesystem"
---

<p>e2mv – moves or renames files on an ext2fs filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2mv [options] files... dest</code></pre><h2>DESCRIPTION</h2>
<p>The <b>e2mv</b> command moves or renames files on an ext2fs filesystem. The source files must be explicitly stated. It does not use regular expressions, yet.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force the operation to remove any existing files.</dd> 
<dt><b>-s</b></dt> 
<dd>Swap names of the two files.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Rename a file:</p>
<p> <br/> e2cp -v /tmp/boot.img:/boot/grub/grub.conf /boot/grub/grub.conf.old</p>
<p>If `/boot/grub/grub.conf.old` already exists and is not a directory, this will fail. Use `-f` to force removal.</p>
<p>Move a file to a different directory (`/data/processed`):</p>
<p> <br/> e2cp -v /dev/hdb1:/data/input0.txt /data/processed</p>
<p>To swap the names of two files:</p>
<p> <br/> e2cp -vs /tmp/boot.img:/boot/grub/grub.conf /boot/grub/grub.conf.bk</p>
<p>To swap two files and use a new name for the first one:</p>
<p> <br/> e2cp -vs boot.img:/boot/grub/grub.conf /boot/grub/grub.c2 /boot/grub/grub.c1</p>
<p> <br/> `/boot/grub/grub.conf` is now `/boot/grub/grub.c1` and <br/> `/boot/grub/grub.c2` is now `/boot/grub/grub.conf`</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
