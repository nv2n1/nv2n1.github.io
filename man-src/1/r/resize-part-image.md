---

title: "resize-part-image(1)"
name: "resize-part-image"
section: "1"
letter: "r"
url: "/docs/linux/man/1-resize-part-image/"
description: "resize-part-image – resize a partition image"
---

<p>resize-part-image – resize a partition image</p>
 <h2>SYNOPSIS</h2>
<pre><code>resize-part-image [ options ] IMAGE SIZE [OUTPUT]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-v | --verbose</b></dt> 
<dd>show output of resize and fsck commands</dd> 
<dt><b>IMAGE</b></dt> 
<dd>Target file for resizing</dd> 
<dt><b>SIZE</b></dt> 
<dd>New size is specified per <a href="/docs/linux/man/8-resize2fs/">resize2fs</a>(8), e.g. &quot;1G&quot; for 1 gigabyte</dd> 
<dt><b>[OUTPUT]</b></dt> 
<dd>If OUTPUT filename is given, do not modify 'IMAGE', but create new file 'OUTPUT'  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Resize a partition image to a new size.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8)</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@canonical.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
