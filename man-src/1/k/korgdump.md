---
title: "korgdump(1)"
name: "korgdump"
section: "1"
letter: "k"
url: "/docs/linux/man/1-korgdump/"
description: "korgdump – List information about sound files in KORG synthesizer format."
---

<p>korgdump – List information about sound files in KORG synthesizer format.</p> <h2>SYNOPSIS</h2>
<pre><code>korgdump [ -v ] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Prints out detailed information of sample based sound files (either with .KMP or .KSF file type extension) used with KORG synthesizer keyboards like Trinity, Triton, OASYS, M3 or Kronos.</p>
<p>There is no support for .PCG files in this version of korgdump yet.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> FILE</b></dt> 
<dd>filename of a sample based sound file as used with KORG synthesizer keyboards (.KMP or .KSF file)</dd> 
<dt><b> -v</b></dt> 
<dd>print version and exit  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>korg2gig(1),</b> <b>akaidump(1),</b> <b>rifftree(1),</b> <b>gigdump(1),</b> <b>dlsdump(1),</b> <b>sf2dump(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
