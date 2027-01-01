---
title: "lzmadec(1)"
name: "lzmadec"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzmadec/"
description: "xzdec, lzmadec – Small .xz and .lzma decompressors"
---

<p>xzdec, lzmadec – Small .xz and .lzma decompressors</p> <h2>SYNOPSIS</h2>
<pre><code>xzdec [option...] [file...]
lzmadec [option...] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>xzdec</b> is a liblzma-based decompression-only tool for <b>.xz</b> (and only <b>.xz</b>) files. <b>xzdec</b> is intended to work as a drop-in replacement for <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) in the most common situations where a script has been written to use <b>xz --decompress --stdout</b> (and possibly a few other commonly used options) to decompress <b>.xz</b> files. <b>lzmadec</b> is identical to <b>xzdec</b> except that <b>lzmadec</b> supports <b>.lzma</b> files instead of <b>.xz</b> files.</p>
<p>To reduce the size of the executable, <b>xzdec</b> doesn't support multithreading or localization, and doesn't read options from <b>XZ_DEFAULTS</b> and <b>XZ_OPT</b> environment variables. <b>xzdec</b> doesn't support displaying intermediate progress information: sending <b>SIGINFO</b> to <b>xzdec</b> does nothing, but sending <b>SIGUSR1</b> terminates the process instead of displaying progress information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--decompress</b>, <b>--uncompress</b></dt> 
<dd>Ignored for <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) compatibility. <b>xzdec</b> supports only decompression.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Ignored for <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) compatibility. <b>xzdec</b> never creates or removes any files.</dd> 
<dt><b>-c</b>, <b>--stdout</b>, <b>--to-stdout</b></dt> 
<dd>Ignored for <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) compatibility. <b>xzdec</b> always writes the decompressed data to standard output.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Specifying this once does nothing since <b>xzdec</b> never displays any warnings or notices. Specify this twice to suppress errors.</dd> 
<dt><b>-Q</b>, <b>--no-warn</b></dt> 
<dd>Ignored for <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) compatibility. <b>xzdec</b> never uses the exit status 2.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit successfully.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the version number of <b>xzdec</b> and liblzma.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>All was good.</dd> 
<dt><b>1</b></dt> 
<dd>An error occurred.</dd>
</dl>
<p><b>xzdec</b> doesn't have any warning messages like <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) has, thus the exit status 2 is not used by <b>xzdec</b>.</p> <h2>NOTES</h2>
<p>Use <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) instead of <b>xzdec</b> or <b>lzmadec</b> for normal everyday use. <b>xzdec</b> or <b>lzmadec</b> are meant only for situations where it is important to have a smaller decompressor than the full-featured <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1).</p>
<p><b>xzdec</b> and <b>lzmadec</b> are not really that small. The size can be reduced further by dropping features from liblzma at compile time, but that shouldn't usually be done for executables distributed in typical non-embedded operating system distributions. If you need a truly small <b>.xz</b> decompressor, consider using XZ Embedded.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xz/">xz</a></b>(1)</p>
<p>XZ Embedded: &lt;https://tukaani.org/xz/embedded.html&gt;</p>
