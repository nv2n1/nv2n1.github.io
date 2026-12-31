---

title: "uncpk(1)"
name: "uncpk"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uncpk/"
description: "uncpk – manage c64 cpk archives"
---

<p>uncpk – manage c64 cpk archives</p>
 <h2>SYNOPSIS</h2>
<pre><code>uncpk [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>uncpk</b> is an archive tool for Commodore 64 .cpk-format archives.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>c</b></dt> 
<dd>Create an archive.</dd> 
<dt><b>x</b></dt> 
<dd>Extract from an archive.</dd> 
<dt><b>l</b></dt> 
<dd>List contents of archive.</dd> 
<dt><b>a</b></dt> 
<dd>Add a file to the archive.</dd> 
<dt><b>v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>uncpk c foo.cpk bar</b></dt> 
<dd>Create archive <b>foo.cpk</b> with the single file <b>bar</b> inside it.</dd> 
<dt><b>uncpk a foo.cpk bar</b></dt> 
<dd>Add file <b>bar</b> to archive <b>foo.cpk</b> (which must already exist).</dd> 
<dt><b>uncpk x foo.cpk</b></dt> 
<dd>Extract all files from archive <b>foo.cpk</b>.</dd> 
<dt><b>uncpk l foo.cpk</b></dt> 
<dd>List contents of archive <b>foo.cpk</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-file65/">file65</a></b>(1), <b><a href="/docs/linux/man/1-ldo65/">ldo65</a></b>(1), <b><a href="/docs/linux/man/1-reloc65/">reloc65</a></b>(1), <b>dxa</b>(1), <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by David Weinehall &lt;tao@acc.umu.se&gt; and Cameron Kaiser &lt;ckaiser@floodgap.com&gt;. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2024 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.</p>
 <h2>WEBSITE</h2>
<p>http://www.floodgap.com/retrotech/xa/</p>
