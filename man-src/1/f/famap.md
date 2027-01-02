---
title: "famap(1)"
name: "famap"
section: "1"
letter: "f"
url: "/docs/linux/man/1-famap/"
description: "famap – prepare Fasta sequence database for re-PCR searches"
---

<p>famap – prepare Fasta sequence database for re-PCR searches</p>
 <h2>SYNOPSIS</h2>
<p>famap [-hV] -b mmapped-file [-t cvt] [fafile ...]</p><p>famap [-hV] -d mmapped-file [ord ...]</p><p>famap [-hV] -l mmapped-file [ord ...]</p><h2>DESCRIPTION</h2>
<p>The program <b>famap</b> is part of the e-PCR suite and is used to build mmapped-file from FASTA files for reverse e-PCR searches</p>
 <h2>OPTIONS</h2>
<p>where cvt (conversion table) is one of:</p>
<dl> 
 
<dd>off - as is (default)</dd> 
 
<dd>n - nucleotide [acgtnACGTN] allowed,</dd> 
 
<dd>N - nucleotide uppercase allowed [ACGTN]</dd> 
 
<dd>nx - nucleotide with ambiguity codes allowed</dd> 
 
<dd>NX - nucleotide with ambiguity codes uppercase   </dd>
</dl> <h2>EXAMPLE</h2><p> famap -tN -b genome.famap org/chr_*.fa</p>
<p> <br/> fahash -b genome.hash -w 12 -f3 ${PWD}/genome.famap</p>
<p> <br/> re-PCR -s genome.hash -n1 -g1 ACTATTGATGATGA AGGTAGATGTTTTT 120-200</p>
<p>See famap(1) and re-pcr(1)</p>
 <h2>SEE ALSO</h2>
<p>/usr/share/doc/ncbi-epcr/README.txt</p>
<p>bioperl(1), e-pcr(1), famap(1) and re-pcr(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
