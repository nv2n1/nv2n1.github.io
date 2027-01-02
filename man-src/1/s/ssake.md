---
title: "ssake(1)"
name: "ssake"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssake/"
description: "ssake – assembling millions of very short DNA sequences"
---

<p>ssake – assembling millions of very short DNA sequences</p>
 <h2>SYNOPSIS</h2>
<pre><code>Progressive assembly of millions of short DNA sequences by k-mer search through a prefix tree and 3' extension.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>Fasta file containing all the [paired (-p 1) / unpaired (-p 0)] reads (required) <b>paired reads must now be separated by &quot;:&quot;</b></dd> 
<dt>-s</dt> 
<dd>Fasta file containing sequences to use as seeds exclusively (specify only if different from read set, optional)</dd> 
<dt>-m</dt> 
<dd>Minimum number of overlapping bases with the seed/contig during overhang consensus build up (default -m 16)</dd> 
<dt>-o</dt> 
<dd>Minimum number of reads needed to call a base during an extension (default -o 3)</dd> 
<dt>-r</dt> 
<dd>Minimum base ratio used to accept a overhang consensus base (default -r 0.7)</dd> 
<dt>-t</dt> 
<dd>Trim up to -t base(s) on the contig end when all possibilities have been exhausted for an extension (default -t 0)&gt;</dd> 
<dt>-p</dt> 
<dd>Paired-end reads used? (-p 1=yes, -p 0=no, default -p 0)</dd> 
<dt>-v</dt> 
<dd>Runs in verbose mode (-v 1=yes, -v 0=no, default -v 0, optional)</dd> 
<dt>-b</dt> 
<dd>Base name for your output files (optional)</dd>
</dl>
<p>============ Options below only considered with -p 1 ============</p>
<dl> 
<dt>-d</dt> 
<dd>Mean distance expected/observed between paired-end reads (default -d 200, optional)</dd> 
<dt>-e</dt> 
<dd>Error (%) allowed on mean distance e.g. -e 0.75 == distance +/- 75% (default -e 0.75, optional)</dd> 
<dt>-k</dt> 
<dd>Minimum number of links (read pairs) to compute scaffold (default -k 2, optional)</dd> 
<dt>-a</dt> 
<dd>Maximum link ratio between two best contig pairs *higher values lead to least accurate scaffolding* (default -a 0.70, optional)</dd> 
<dt>-z</dt> 
<dd>Minimum contig size to track paired-end reads (default -z 50, optional)</dd> 
<dt>-g</dt> 
<dd>Fasta file containing unpaired sequence reads (optional)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/doc/ssake/SSAKE.readme between</p>
 <h2>AUTHORS</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
