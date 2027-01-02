---
title: "gigextract(1)"
name: "gigextract"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gigextract/"
description: "gigextract – Extract samples from Gigasampler (.gig) files."
---

<p>gigextract – Extract samples from Gigasampler (.gig) files.</p> <h2>SYNOPSIS</h2>
<pre><code>gigextract [ -v ] GIGFILE DESTDIR [SAMPLENR] [ [SAMPLENR] ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Extract samples from Gigasampler (.gig) files. All extracted samples will be written in .wav format. You must at least supply name of the .gig input file and an output path where all extracted samples should be written to. By default <b>gigextract</b> extracts all samples contained in the Gigasampler file, even if they are not linked by any instrument in the .gig file, but you can also extract only particular samples by supplying a list of samples indices at the end of the command line. You can use the <b>gigdump</b>(1) tool to see the list of available samples and their sample indices of a Gigasampler file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> GIGFILE</b></dt> 
<dd>filename of the input Gigasampler file</dd> 
<dt><b> DESTDIR</b></dt> 
<dd>output path where all samples should be extracted to</dd> 
<dt><b> SAMPLENR</b></dt> 
<dd>optional index of sample(s) to be exclusively extracted</dd> 
<dt><b> -v</b></dt> 
<dd>print version and exit  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gigdump(1),</b> <b>gigmerge(1),</b> <b>gig2mono(1),</b> <b>gig2stereo(1),</b> <b>wav2gig(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
