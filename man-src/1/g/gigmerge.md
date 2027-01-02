---
title: "gigmerge(1)"
name: "gigmerge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gigmerge/"
description: "gigmerge – Merges several Gigasampler (.gig) files to one Gigasampler file."
---

<p>gigmerge – Merges several Gigasampler (.gig) files to one Gigasampler file.</p> <h2>SYNOPSIS</h2>
<pre><code>gigmerge [ -v ] GIGFILE1 GIGFILE2 [ ... ] NEWGIGFILE</code></pre><h2>DESCRIPTION</h2>
<p>Takes a list of Gigasampler (.gig) files as input and merges their content to one new single Gigasampler file. Note: There is no check for duplicate (equivalent) samples yet. That means, if for example 2 input files use the exact same sample, then this sample will exist twice in the output file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> GIGFILE1</b></dt> 
<dd>filename of input Gigasampler file</dd> 
<dt><b> GIGFILE2</b></dt> 
<dd>filename of input Gigasampler file</dd> 
<dt><b> NEWGIGFILE</b></dt> 
<dd>filename of merged output Gigasampler file</dd> 
<dt><b> -v</b></dt> 
<dd>print version and exit  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gigextract(1),</b> <b>gigdump(1),</b> <b>gig2mono(1),</b> <b>gig2stereo(1),</b> <b>wav2gig(1),</b> <b>dlsdump(1),</b> <b>rifftree(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
