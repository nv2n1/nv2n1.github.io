---
title: "e-PCR(1)"
name: "e-pcr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e-pcr/"
description: "e-PCR – Find sequence tagged sites (STS) in DNA sequences"
---

<p>e-PCR – Find sequence tagged sites (STS) in DNA sequences</p> <h2>SYNOPSIS</h2>
<pre><code>e-PCR [-hV] [posix-options] stsfile [fasta ...] [compat-options]</code></pre><h2>DESCRIPTION</h2>
<p>The program substitutes blast in the location of pairs primers on the genome that may yield a PCR product.</p>
 <h2>OPTIONS</h2>
<p>posix-options are:</p>
<dl> 
<dt><b>-m=</b><i>##</i><i> </i></dt> 
<dd>Margin (default 50)</dd> 
<dt><b>-w=</b><i>##</i><i> </i></dt> 
<dd>Wordsize (default 7)</dd> 
<dt><b>-n=</b><i>##</i><i> </i></dt> 
<dd>Max mismatches allowed (default 0)</dd> 
<dt><b>-g=</b><i>##</i><i> </i></dt> 
<dd>Max indels allowed (default 0)</dd> 
<dt><b>-f=</b><i>##</i><i> </i></dt> 
<dd>Use ## disontiguous words, slow if ##&gt;1</dd> 
<dt><b>-o=</b><i>##</i><i> </i></dt> 
<dd>Set output file</dd> 
<dt><b>-t=</b><i>##</i><i> </i></dt> 
<dd>Set output format:</dd> 
 
<dd>1 - classic, range (pos1..pos2)</dd> 
 
<dd>2 - classic, midpoint</dd> 
 
<dd>3 - tabular</dd> 
 
<dd>4 - tabular with alignment in comments (slow)</dd> 
<dt><b>-d=</b><i>##-##</i><i> </i></dt> 
<dd>Set default size range (default 100-350)</dd> 
<dt><b>-p=</b><i>+-</i><i> </i></dt> 
<dd>Turn hits postprocess on/off</dd> 
<dt><b>-v=</b><i>##</i><i> </i></dt> 
<dd>Verbosity flags</dd> 
<dt><b>-a=</b><i>a|f</i><i> </i></dt> 
<dd>Use presize alignments (only if gaps&gt;0), slow</dd> 
 
<dd>a - Always or f - as Fallback</dd> 
<dt><b>-x=</b><i>+-</i><i> </i></dt> 
<dd>Use 5'-end lowercase masking of primers (default -)</dd> 
<dt><b>-u=</b><i>+-</i><i> </i></dt> 
<dd>Uppercase all primers (default -)  </dd>
</dl>
<p>compat-options (duplicate posix-options) are</p>
<dl> 
<dt><b>M=</b><i>##</i><i> </i></dt> 
<dd>Margin (default 50)</dd> 
<dt><b>W=</b><i>##</i><i> </i></dt> 
<dd>Wordsize (default 7)</dd> 
<dt><b>N=</b><i>##</i><i> </i></dt> 
<dd>Number of mismatches allowed (default 0)</dd> 
<dt><b>G=</b><i>##</i><i> </i></dt> 
<dd>Max indels allowed (default 0)</dd> 
<dt><b>F=</b><i>##</i><i> </i></dt> 
<dd>Use ## discontinuous words</dd> 
<dt><b>O=</b><i>##</i><i> </i></dt> 
<dd>Set output file to ##</dd> 
<dt><b>T=</b><i>##</i><i> </i></dt> 
<dd>Set output format (1..3)</dd> 
<dt><b>D=</b><i>##-##</i><i> </i></dt> 
<dd>Set default size range</dd> 
<dt><b>P=</b><i>+-</i><i> </i></dt> 
<dd>Postprocess hits on/off</dd> 
<dt><b>V=</b><i>##</i><i> </i></dt> 
<dd>Verbosity flags</dd> 
<dt><b>A=</b><i>a|f</i><i> </i></dt> 
<dd>Use presize alignments (only if gaps&gt;0), slow</dd> 
 
<dd>a - Always or f - as Fallback</dd> 
<dt><b>X=</b><i>+-</i><i> </i></dt> 
<dd>Use 5'-end lowercase masking of primers (default -)</dd> 
<dt><b>U=</b><i>+-</i><i> </i></dt> 
<dd>Uppercase all primers (default -)</dd> 
<dt><b>-mid</b> </dt> 
<dd>Same as T=2  </dd>
</dl>
<p>For information about further options just call <b>e-PCR</b> without any options.</p>
 <h2>SEE ALSO</h2>
<p>/usr/share/doc/ncbi-epcr/README.txt</p>
<p>bioperl(1), re-pcr(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Steffen Moeller &lt;moeller@debian.org&gt; and Andreas Tille &lt;tille@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
