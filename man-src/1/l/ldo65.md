---

title: "ldo65(1)"
name: "ldo65"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldo65/"
description: "ldo65 – linker for o65 object files"
---

<p>ldo65 – linker for o65 object files</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldo65 [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>ldo65</b> is a linker for files in the o65 object format, formerly <b>ld65</b> but renamed to avoid conflicts with the <b>cc65</b> package (a separate product).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b? addr</b></dt> 
<dd>Relocate segment <b>?</b> to <b>addr</b>. <b>?</b> must be either t, d, b or z to indicate the text, data, bss or zero segment respectively. See the <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1) man page for an explanation.</dd> 
<dt><b>-o filename</b></dt> 
<dd>Set output filename. The default is <b>a.o65</b>.</dd> 
<dt><b>-L name</b></dt> 
<dd>Allow label <b>name</b> to remain undefined, even after linking. This option may be specified multiple times for multiple labels.</dd> 
<dt><b>-U</b></dt> 
<dd>Allow any label to remain undefined, even after linking.</dd> 
<dt><b>-G</b></dt> 
<dd>Suppress writing of globals.</dd> 
<dt><b>-g name</b></dt> 
<dd>Only export global <b>name</b>. This option may be specified multiple times for multiple globals.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-file65/">file65</a></b>(1), <b><a href="/docs/linux/man/1-reloc65/">reloc65</a></b>(1), <b><a href="/docs/linux/man/1-uncpk/">uncpk</a></b>(1), <b>dxa</b>(1), <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by David Weinehall &lt;tao@acc.umu.se&gt; and Cameron Kaiser &lt;ckaiser@floodgap.com&gt;. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2024 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.</p>
 <h2>WEBSITE</h2>
<p>http://www.floodgap.com/retrotech/xa/</p>
