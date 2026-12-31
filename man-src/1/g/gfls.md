---

title: "gfls(1)"
name: "gfls"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfls/"
description: "gfls – list contents of Gfarm directory"
---

<p>gfls – list contents of Gfarm directory</p> <h2>SYNOPSIS</h2>
<pre><code>gfls [options] [path...]</code></pre><h2>DESCRIPTION</h2>
<p>List information of files or contents of directories specified by <i>path</i>.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Do not hide entries starting with ``.''.</p>
<p><b>-A</b></p>
<p>Do not list ``.'' and ``..''.</p>
<p><b>-C</b></p>
<p>Multi-column output. This is the default output format.</p>
<p><b>-D</b></p>
<p>Display dirset name of the directory quota feature.</p>
<p><b>-d</b></p>
<p>List directory entries instead of the contents.</p>
<p><b>-e</b></p>
<p>Display effective permissions for a file.</p>
<p><b>-E</b> <i>seconds</i></p>
<p>Specifies seconds to hold attribute cache. If 0 is specified, attributes won't be cached.</p>
<p><b>-F</b></p>
<p>Append indicator (one of */=@|) to entries.</p>
<p><b>-h</b></p>
<p>Display numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1024, &quot;M&quot; means 1,048,576.</p>
<p><b>-i</b></p>
<p>Display inode number.</p>
<p><b>-l</b></p>
<p>List in long format, including mode, owner, group, size in bytes, time of last modification for each file.</p>
<p><b>-r</b></p>
<p>Reverse the order while sorting.</p>
<p><b>-R</b></p>
<p>Recursively lists subdirectories encountered.</p>
<p><b>-S</b></p>
<p>Sort by file size.</p>
<p><b>-t</b></p>
<p>Sort by time stamp instead of by name.</p>
<p><b>-T</b></p>
<p>With the <b>-l</b> option, show complete date format.</p>
<p><b>-1</b></p>
<p>Prints one entry per line of output.</p>
<p><b>-?</b></p>
<p>displays a list of command options.</p>
