---
title: "e2tools(7)"
name: "e2tools"
section: "7"
letter: "e"
url: "/docs/linux/man/7-e2tools/"
description: "e2tools – utilities to manipulate files in an ext2/ext3 filesystem"
---

<p>e2tools – utilities to manipulate files in an ext2/ext3 filesystem</p> <h2>DESCRIPTION</h2>
<p>E2tools is a simple set of GPL'ed utilities to read, write, and manipulate files in an ext2/ext3 filesystem. These utilities access a filesystem directly using the ext2fs library. I wrote these tools in order to copy files into a linux filesystem on a machine that does not have ext2 support. Of course, they can also be used on a linux machine to read/write to disk images or floppies without having to mount them or have root access.</p>
<p>Supported functionality:</p>
<dl> 
<dt><b>e2cp</b></dt> 
<dd>copy files</dd> 
<dt><b>e2mv</b></dt> 
<dd>move files</dd> 
<dt><b>e2rm</b></dt> 
<dd>remove files</dd> 
<dt><b>e2mkdir</b></dt> 
<dd>create directory</dd> 
<dt><b>e2ln</b></dt> 
<dd>create hard links</dd> 
<dt><b>e2ls</b></dt> 
<dd>list files/directories</dd> 
<dt><b>e2tail</b></dt> 
<dd>output the last part of a file</dd>
</dl>
<p>In general, to specify a directory or file on an ext2 filesystem for the e2tools utilities, use the following form:</p>
<dl> 
 
<dd>filesystem:directory_path</dd>
</dl>
<p>The filesystem can be an unmounted partition or a regular file that's been formatted to contain an ext2 filesystem. In general, if a command takes multiple file names on the command line, if the first one contains an ext2 file specification, the rest of the files are assumed to be on the same filesystem until another one is explicitly stated:</p>
<dl> 
 
<dd>/tmp/boot.img:/tmp/file1</dd> 
 
<dd>/tmp/file2</dd> 
 
<dd>/tmp/file3</dd> 
 
<dd>/tmp/boot2.img:/tmp/file4</dd>
</dl>
<p>Files 1-3 are on /tmp/boot.img and the last file is on /tmp/boot2.img</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
