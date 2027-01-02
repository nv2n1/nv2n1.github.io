---
title: "mafft-homologs(1)"
name: "mafft-homologs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mafft-homologs/"
description: "mafft-homologs – aligns sequences together with homologues automatically collected from SwissProt via NCBI BLAST"
---

<p>mafft-homologs – aligns sequences together with homologues automatically collected from SwissProt via NCBI BLAST</p> <h2>SYNOPSIS</h2>
<pre><code>mafft-homologs [options] input [&gt; output]</code></pre><h2>DESCRIPTION</h2>
<p>The accuracy of an alignment of a few distantly related sequences is considerably improved when being aligned together with their close homologs. The reason for the improvement is probably the same as that for PSI-BLAST. That is, the positions of highly conserved residues, those with many gaps and other additional information is brought by close homologs. According to Katoh et al. (2005), the improvement by adding close homologs is 10% or so, which is comparable to the improvement by incorporating structural information of a pair of sequences. Mafft-homologs in a mafft server works like this:</p>
<p>1.Collect a number (50 by default) of close homologs (E=1e-10 by default) of the input sequences.</p>

<p>2.Align the input sequences and homologs all together using the L-INS-i strategy.</p>

<p>3.Remove the homologs.</p> <h2>OPTIONS</h2> <p><b>-a</b> <i></i><i>n</i></p>
<p>The number of collected sequences (default: 50).</p>
<p><b>-e</b> <i></i><i>n</i></p>
<p>Threshold value (default: 1e-10).</p>
<p><b>-o</b> <i></i><i>xxx</i></p>
<p>Options for mafft (default: &quot; --op 1.53 --ep 0.123 --maxiterate 1000 --localpair --reorder&quot;).</p>
<p><b>-l</b></p>
<p>Locally carries out BLAST searches instead of NCBI BLAST (requires locally installed BLAST and a database).</p>
<p><b>-f</b></p>
<p>Outputs collected homologues also (default: off).</p>
<p><b>-w</b></p>
<p>entire sequences are subjected to BLAST search (default: well-aligned region only)</p> <h2>REQUIREMENTS</h2> <p>MAFFT version &gt; 5.58.</p>
<p>Either of</p> <p>lynx (when remote BLAST server is used)</p>
<p>BLAST and a protein sequence database (when local BLAST is used)</p> <h2>REFERENCES</h2> <p>Katoh, Kuma, Toh and Miyata (Nucleic Acids Res. 33:511-518, 2005) MAFFT version 5: improvement in accuracy of multiple sequence alignment.</p> <h2>SEE ALSO</h2> <p><b>mafft</b>(1)</p> <h2>AUTHORS</h2> <p><b>Kazutaka Katoh</b> &lt;katoh_at_bioreg.kyushu-u.ac.jp.&gt;</p>

<dl> 
 
<dd>Wrote Mafft.</dd>
</dl>
<p><b>Charles Plessy</b> &lt;charles-debian-nospam@plessy.org&gt;</p>

<dl> 
 
<dd>Wrote this manpage in DocBook XML for the Debian distribution, using Mafft's homepage as a template.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2007 Kazutaka Katoh (mafft)
<br/>
Copyright © 2007 Charles Plessy (this manpage)
</p><p>Mafft and its manpage are offered under the following conditions:</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>

<p>1.Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>

<p>2.Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>

<p>3.The name of the author may not be used to endorse or promote products derived from this software without specific prior written permission.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE. <br/>
</p>
