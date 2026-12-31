---

title: "tzxlist(1)"
name: "tzxlist"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tzxlist/"
description: "tzxlist – Sinclair ZX Spectrum “real” tape file lister"
---

<p>tzxlist – Sinclair ZX Spectrum “real” tape file lister</p> <h2>SYNOPSIS</h2>
<pre><code>tzxlist [OPTION] tapefile...</code></pre><h2>DESCRIPTION</h2>
<p>tzxlist outputs a description of the contents of TZX, TAP, PZX and Warajevo TAP tape files.</p>
<p>On supported systems it attempts to handle conversions of the de-facto standard TZX Windows-1252 character encoding to the charset used on the current system. If a problem with conversion is encountered any applicable strings will be output as-is.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>block number</i></dt> 
<dd>The block number specified will be dumped to files: the header (.hdr), the data (.dat) and a description (.dsc). The former two are binary files and the latter is a text file. Set -1 for all blocks.</dd> 
<dt>-h, --help</dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt>-V, --version</dt> 
<dd>output version information.</dd> 
<dt><i>tapefile</i></dt> 
<dd>specifies a tape file whose contents are to be listed.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/1-listbasic/">listbasic</a></i>(1), <i><a href="/docs/linux/man/1-tapeconv/">tapeconv</a></i>(1) <i>tape2pulses</i>(1)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
<p>Darren Salt wrote this man page.</p>
