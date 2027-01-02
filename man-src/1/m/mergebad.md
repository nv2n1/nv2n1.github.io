---
title: "mergebad(1)"
name: "mergebad"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mergebad/"
description: "mergebad – merge multiple images into one"
---

<p><b>mergebad </b>- merge multiple images into one</p> <h2>SYNOPSIS</h2>
<pre><code>mergebad -i &lt;mapfile&gt;&lt;imagefile&gt; -o &lt;output_file&gt; -l &lt;mapfile&gt; -s &lt;size&gt; -v -h</code></pre><h2>DESCRIPTION</h2>
<p><b>mergebad</b> merges multiple images into one. This can be useful when you have, for example, multiple CDs with the same data which are all damaged. In such case, you can then first use recoverdm to retrieve the data from the damaged CDs into image files and then combine them into one image with <b>mergebad</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-i</b> &lt;mapfile&gt; &lt;imagefile&gt;</b></dt> 
<dd>With <b>-i</b> one selects a mapfile+imagefile to read.</dd> 
<dt><b><b>-o</b> &lt;output_file&gt;</b></dt> 
<dd>File to write output to.</dd> 
<dt><b><b>-l</b> &lt;mapfile&gt;</b></dt> 
<dd>In case all input images had a bad block on the same place, this file will list those blocks.</dd> 
<dt><b><b>-s</b> &lt;size&gt;</b></dt> 
<dd>Limit or extend the size of the output image.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Be verbose.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>This help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>recoverdm</b>(1)</p> <h2>AUTHOR</h2>
<p>The <b>mergebad</b> is part of recoverdm and was written by Folkert van Heusden &lt;folkert@vanheusden.com&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
