---
title: "edfcat(1)"
name: "edfcat"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edfcat/"
description: "edfcat – EDF file channel mixer/converter."
---

<p>	edfcat -- EDF file channel mixer/converter.</p> <h2>SYNOPSIS</h2>
<pre><code>edfcat OPERATION OPERANDS</code></pre><h2>DESCRIPTION</h2>
<p><b>edfcat</b> is a tool to manipulate EDF file channels. Currently, two operations are supported: (1) ascii-&gt;edf conversion (multichannel conversion restricted to channels with identical samplerate), and (2) channel pruning.</p>
<dl> 
<dt>conv <b>FILE.ascii</b> <b>SAMPLERATE</b> <b>RECORD_SIZE</b></dt> 
<dd>Convert samples in <b>FILE.ascii</b> into <b>FILE.ascii.edf</b>. Multiple columns in the source file will be converted as individual channels. <p>On success, physical_min/max in each channel will be set to the absolute min/max of all channel data, widened symmetrically to whichever boundary is farther from 0 (thus, a range of -2:3 becomes -3:3, as will -3:2).</p> </dd> 
<dt>prune <b>FILE.edf</b> <b>N1[,N2,...]</b></dt> 
<dd>Create a copy of source file (FILE-mod.edf) only keeping channels <b>N1,N2,...</b> (1-based).</dd>
</dl> <h2>SEE ALSO</h2>
<p>aghermann(1), edfhed-gtk(1), edfhed(1).</p> <h2>AUTHOR</h2>
<p>edfcat is written by Andrei Zavada &lt;johnhommer@gmail.com&gt; as part of the Aghermann project.</p>
