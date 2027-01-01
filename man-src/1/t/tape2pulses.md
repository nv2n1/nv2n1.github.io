---
title: "tape2pulses(1)"
name: "tape2pulses"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tape2pulses/"
description: "tape2pulses – Sinclair ZX Spectrum tape pulse dumper"
---

<p>tape2pulses – Sinclair ZX Spectrum tape pulse dumper</p> <h2>SYNOPSIS</h2>
<pre><code>tape2pulses infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>tape2pulses dumps the pulse information from ZX Spectrum tape images to text files.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt>-V, --version</dt> 
<dd>output version information.</dd> 
<dt><i>infile</i></dt> 
<dd>specifies the tape file to be converted. This file can be in any of the tape formats supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3).</dd> 
<dt><i>outfile</i></dt> 
<dd>specifies the output text file, if set to “-” will write the file to standard output.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3), <i><a href="/docs/linux/man/1-listbasic/">listbasic</a></i>(1), <i><a href="/docs/linux/man/1-tapeconv/">tapeconv</a></i>(1), <i><a href="/docs/linux/man/1-tzxlist/">tzxlist</a></i>(1), <i><a href="/docs/linux/man/1-snap2tzx/">snap2tzx</a></i>(1), <i>tape2pulses</i>(1) <i><a href="/docs/linux/man/1-tape2wav/">tape2wav</a></i>(1)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Fredrick Meunier (fredm@spamcop.net).</p>
