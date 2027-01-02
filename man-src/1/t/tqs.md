---
title: "tqs(1)"
name: "tqs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tqs/"
description: "tqs – Trim Quality Solexa-Illumina Sequences"
---

<p>tqs – Trim Quality Solexa-Illumina Sequences</p>
 <h2>SYNOPSIS</h2>
<pre><code>Quality trim solexa-Illumina sequence reads using user-defined thresholds.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-h, --help </dt> 
<dd>show this help message and exit</dd> 
<dt>-f SEQFILE, --sequence file=SEQFILE</dt> 
<dd>Illumina sequence file - Output format from the 1G Genome Analyzer (_seq.txt): <br/> 7 1 255 669 <br/> AACCCCCACTCCTACAACGCCATCATTCCCCTCGAC</dd> 
<dt>-q QUALFILE, --qual file=QUALFILE </dt> 
<dd>A prb file containing all the Illumina intensities, as outputted by the 1G Genome Analyzer (_prb.txt)</dd> 
<dt>-l MER, --length=MER </dt> 
<dd>Length of sequence reads (i.e. Number of sequencing cycles, default=36)</dd> 
<dt>-t THRESHOLD, --threshold=THRESHOLD</dt> 
<dd>Base intensity threshold value (-40 to 40, default=5)</dd> 
<dt>-d DIFF, --difference=DIFF </dt> 
<dd>Base intensity difference between top intensity and second best (1 to 80, default=5)</dd> 
<dt>-c CONSEC, --consec=CONSEC </dt> 
<dd>Minimum number of consecutive bases passing threshold values (default=20)</dd> 
<dt>-v, --verbose </dt> 
<dd>Runs in Verbose mode.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/doc/ssake/TQS.readme</p>
 <h2>AUTHORS</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
