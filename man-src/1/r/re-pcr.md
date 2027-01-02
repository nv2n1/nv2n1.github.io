---
title: "re-PCR(1)"
name: "re-pcr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-re-pcr/"
description: "re-PCR – Find sequence tagged sites (STS) in DNA sequences"
---

<p>re-PCR – Find sequence tagged sites (STS) in DNA sequences</p> <h2>SYNOPSIS</h2>
<p>re-PCR [-hV] -p hash-file [-g gaps] [-n mism] [-lq] [primer ...]</p><p>re-PCR [-hV] -P hash-file [-g gaps] [-n mism] [-l] [-m margin] [-O+|-] [-C batchcnt] [-o outfile] [-r+|-] [primers-file ...]</p><p>re-PCR [-hV] -s hash-file [-g gaps] [-n mism] [-lq] [-m margin] [-o outfile] [-r+|-] [left right lo[-hi] [...]]</p><p>re-PCR [-hV] -S hash-file [-g gaps] [-n mism] [-lq] [-m margin] [-O+|-] [-C batchcnt] [-o outfile] [-r+|-] [stsfile ...]</p><h2>DESCRIPTION</h2>
<p>Implements reverse searching (called Reverse e-PCR) to make it feasible to search the human genome sequence and other large genomes by performing STS and primer searches.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p=</b><i>hash-file</i><i> </i></dt> 
<dd>Perform primer lookup using hash-file</dd> 
<dt><b>-P=</b><i>hash-file</i><i> </i></dt> 
<dd>Perform primer lookup using hash-file</dd> 
<dt><b>-s=</b><i>hash-file</i><i> </i></dt> 
<dd>Perform STS lookup using hash-file</dd> 
<dt><b>-S=</b><i>hash-file</i><i> </i></dt> 
<dd>Perform STS lookup using hash-file</dd> 
<dt><b>-n=</b><i>mism</i><i> </i></dt> 
<dd>Set max allowed mismatches per primer for lookup</dd> 
<dt><b>-g=</b><i>gaps</i><i> </i></dt> 
<dd>Set max allowed indels per primer for lookup</dd> 
<dt><b>-m=</b><i>margin</i><i> </i></dt> 
<dd>Set variability for STS size for lookup</dd> 
<dt><b>-l</b> </dt> 
<dd>Use presize alignments (only if gaps&gt;0)</dd> 
<dt><b>-G</b> </dt> 
<dd>Print alignments in comments</dd> 
<dt><b>-d=</b><i>min-max</i><i> </i></dt> 
<dd>Set default STS size</dd> 
<dt><b>-r=</b><i>+|-</i><i> </i></dt> 
<dd>Enable/disable reverse STS lookup</dd> 
<dt><b>-O=</b><i>+|-</i><i> </i></dt> 
<dd>Enable/disable syscall optimisation</dd> 
<dt><b>-C=</b><i>batchcnt</i><i> </i></dt> 
<dd>Set number of STSes per batch</dd> 
<dt><b>-o=</b><i>outfile</i><i> </i></dt> 
<dd>Set output file name</dd> 
<dt><b>-q</b> </dt> 
<dd>Quiet (no progress indicator)  </dd>
</dl> <h2>EXAMPLE</h2><p> famap -tN -b genome.famap org/chr_*.fa</p>
<p> <br/> fahash -b genome.hash -w 12 -f3 ${PWD}/genome.famap</p>
<p> <br/> re-PCR -s genome.hash -n1 -g1 ACTATTGATGATGA AGGTAGATGTTTTT 120-200</p>
<p>See famap(1) and fahash(1)</p>
 <h2>SEE ALSO</h2>
<p>/usr/share/doc/ncbi-epcr/README.txt</p>
<p>bioperl(1), e-pcr(1), famap(1) and fahash(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
