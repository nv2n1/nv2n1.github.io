---
title: "gig2mono(1)"
name: "gig2mono"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gig2mono/"
description: "gig2mono – Converts Gigasampler (.gig) files from stereo to mono."
---

<p>gig2mono – Converts Gigasampler (.gig) files from stereo to mono.</p> <h2>SYNOPSIS</h2>
<pre><code>gig2mono [ -v ] [ -r ] [ --left | --right | --mix ] FILE_OR_DIR1 [ FILE_OR_DIR2 ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Takes a list of Gigasampler (.gig) files and / or directories as argument(s) and converts the individual Gigasampler files from stereo to mono audio format. Given directories are scanned for .gig files. The Gigasampler files are directly modified, not copied. Gigasampler files already being in mono format are ignored. Since at this point the Gigasampler format only defines mono and stereo samples, this program currently also assumes all samples in the .gig files provided to be either mono or stereo.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> FILE_OR_DIR1</b></dt> 
<dd>Gigasampler (.gig) filename or directory</dd> 
<dt><b> FILE_OR_DIR2</b></dt> 
<dd>Gigasampler (.gig) filename or directory</dd> 
<dt><b> -v</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b> -r</b></dt> 
<dd>Recurse through subdirectories.</dd> 
<dt><b> --mix</b></dt> 
<dd>Convert by mixing left &amp; right audio channels together (default).</dd> 
<dt><b> --left</b></dt> 
<dd>Convert by using left audio channel data.</dd> 
<dt><b> --right</b></dt> 
<dd>Convert by using right audio channel data.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gig2stereo(1),</b> <b>gigextract(1),</b> <b>gigdump(1),</b> <b>gigmerge(1),</b> <b>wav2gig(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
