---
title: "fahash(1)"
name: "fahash"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fahash/"
description: "fahash – sequence hash builder for reverse e-PCR"
---

<p>fahash – sequence hash builder for reverse e-PCR</p>
 <h2>SYNOPSIS</h2>
<p>fahash [-hV] -b hash-file [-w wdsize] [-f period] [-F fragment_min,fragment_max] [-k] [-c cachesize] [-v 1|2] famap-file ...</p><p>fahash [-hV] -T hash-file [-o outfile]</p><h2>DESCRIPTION</h2>
<p>The program <b>fahash</b> is part of the e-PCR suite and is used to build hash-files, and output word usage statistics for reverse e-PCR searches.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> hash-file</dt> 
<dd>Build hash tables (hash-file) from sequence files,</dd> 
<dt><b>-T</b> hash-file</dt> 
<dd>Print word usage statistics for hash-file</dd> 
<dt><b>-o</b> outfile</dt> 
<dd>Write output to file `outfile'  </dd>
</dl> <h3>build-options:</h3>
<dl> 
<dt><b>-w</b> wordsize</dt> 
<dd>Set word size when building hash tables</dd> 
<dt><b>-f</b> period</dt> 
<dd>Set discontiguity when building hash tables</dd> 
<dt><b>-k</b></dt> 
<dd>Skip repeats when building hash-file</dd> 
<dt><b>-F</b> min,max</dt> 
<dd>Set watermarks for fragment size (in Mb) (version 1 only)</dd> 
<dt><b>-c</b> cachesize</dt> 
<dd>Set cache size (version 2 only)</dd> 
<dt><b>-v</b> ver</dt> 
<dd>Use format version (1|2, 2 is default)  </dd>
</dl> <h2>EXAMPLE</h2><p> famap -tN -b genome.famap org/chr_*.fa</p>
<p> <br/> fahash -b genome.hash -w 12 -f3 ${PWD}/genome.famap</p>
<p> <br/> re-PCR -s genome.hash -n1 -g1 ACTATTGATGATGA AGGTAGATGTTTTT 120-200</p>
<p>See famap(1) and re-pcr(1)</p>
 <h2>SEE ALSO</h2>
<p>/usr/share/doc/ncbi-epcr/README.txt</p>
<p>bioperl(1), e-pcr(1), famap(1) and re-pcr(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
