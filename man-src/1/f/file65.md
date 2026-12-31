---

title: "file65(1)"
name: "file65"
section: "1"
letter: "f"
url: "/docs/linux/man/1-file65/"
description: "file65 – print information for o65 object files"
---

<p>file65 – print information for o65 object files</p>
 <h2>SYNOPSIS</h2>
<pre><code>file65 [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>file65</b> prints file information for files in the o65 object format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print undefined and global labels.</dd> 
<dt><b>-vv</b></dt> 
<dd>Print undefined and global labels, and relocation tables.</dd> 
<dt><b>-P</b></dt> 
<dd>Print the segment end addresses (suitable for the <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1) command line parameter <b>-b</b>).</dd> 
<dt><b>-a offset</b></dt> 
<dd>Print <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1) &quot;ROMmable&quot; parameter for another file behind this one in the same ROM, located at the specified offset.</dd> 
<dt><b>-A offset</b></dt> 
<dd>Does the same thing as <b>-a</b> but only prints the starting address of the next file in the ROM.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldo65/">ldo65</a></b>(1), <b><a href="/docs/linux/man/1-reloc65/">reloc65</a></b>(1), <b><a href="/docs/linux/man/1-uncpk/">uncpk</a></b>(1), <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1), <b>dxa</b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by David Weinehall &lt;tao@acc.umu.se&gt; and Cameron Kaiser &lt;ckaiser@floodgap.com&gt;. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2024 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.</p>
 <h2>WEBSITE</h2>
<p>http://www.floodgap.com/retrotech/xa/</p>
