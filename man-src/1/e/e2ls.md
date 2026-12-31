---

title: "e2ls(1)"
name: "e2ls"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2ls/"
description: "e2ls – list files and directories on an ext2 filesystem"
---

<p>e2ls – list files and directories on an ext2 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2ls [options] file_specification</code></pre><h2>DESCRIPTION</h2>
<p>The <b>e2ls</b> command is used to list files and directories on an ext2 filesystem.</p> <h3>Note</h3>
<p>Files deleted via <b><a href="/docs/linux/man/1-e2rm/">e2rm</a>(1)</b> sometimes will show up even without the <b>-D</b> option. It is being investigated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Show hidden directories.</dd> 
<dt><b>-c</b></dt> 
<dd>Sort by creation time (must include -t when using -l).</dd> 
<dt><b>-d <i>dir</i></b></dt> 
<dd>Open the ext2 filesystem specified by dir.</dd> 
<dt><b>-D</b></dt> 
<dd>Show deleted files bracketed with &gt;&lt;.</dd> 
<dt><b>-f</b></dt> 
<dd>No sorting of the file list.</dd> 
<dt><b>-i</b></dt> 
<dd>Show the inodes (very useful for the -l option).</dd> 
<dt><b>-l</b></dt> 
<dd>Long listing.</dd> 
<dt><b>-n</b></dt> 
<dd>Like -l, but list numeric user and group IDs.</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse the sort order.</dd> 
<dt><b>-t</b></dt> 
<dd>Sort by time.</dd> 
<dt><b>-Z</b></dt> 
<dd>List SELinux label from extended attributes.</dd>
</dl> <h2>EXAMPLES</h2><p> e2ls -a boot.img:. <br/> e2ls -l /dev/hdb1:/data</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
