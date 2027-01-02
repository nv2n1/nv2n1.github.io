---
title: "mafft-profile(1)"
name: "mafft-profile"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mafft-profile/"
description: "mafft – Multiple alignment program for amino acid or nucleotide sequences"
---

<h2>THIS MANUAL IS FOR V6.2XX (2007)</h2>
<p>Recent versions (v7.1xx; 2013 Jan.) have more features than those described below. See also the tips page at http://mafft.cbrc.jp/alignment/software/tips0.html</p> <h2>NAME</h2> <p>mafft - Multiple alignment program for amino acid or nucleotide sequences</p> <h2>SYNOPSIS</h2>
<p>mafft [options] input [&gt; output]</p><p>linsi input [&gt; output]</p><p>ginsi input [&gt; output]</p><p>einsi input [&gt; output]</p><p>fftnsi input [&gt; output]</p><p>fftns input [&gt; output]</p><p>nwns input [&gt; output]</p><p>nwnsi input [&gt; output]</p><p>mafft-profile group1 group2 [&gt; output]</p><p>input, group1 and group2 must be in FASTA format.</p><h2>DESCRIPTION</h2>
<p><b>MAFFT</b> is a multiple sequence alignment program for unix-like operating systems. It offers a range of multiple alignment methods.</p> <h3>Accuracy-oriented methods:</h3>
<p>•L-INS-i (probably most accurate; recommended for &lt;200 sequences; iterative refinement method incorporating local pairwise alignment information):</p><p><b>mafft</b> <b>--localpair</b> <b>--maxiterate</b> <i>1000</i> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>linsi</b> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•G-INS-i (suitable for sequences of similar lengths; recommended for &lt;200 sequences; iterative refinement method incorporating global pairwise alignment information):</p><p><b>mafft</b> <b>--globalpair</b> <b>--maxiterate</b> <i>1000</i> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>ginsi</b> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•E-INS-i (suitable for sequences containing large unalignable regions; recommended for &lt;200 sequences):</p><p><b>mafft</b> <b>--ep</b> <i>0</i> <b>--genafpair</b> <b>--maxiterate</b> <i>1000</i> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>einsi</b> <i>input</i> [&gt; <i>output</i>]</p>
<p>For E-INS-i, the <b>--ep</b> <i>0</i> option is recommended to allow large gaps.</p> <h3>Speed-oriented methods:</h3>
<p>•FFT-NS-i (iterative refinement method; two cycles only):</p><p><b>mafft</b> <b>--retree</b> <i>2</i> <b>--maxiterate</b> <i>2</i> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>fftnsi</b> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•FFT-NS-i (iterative refinement method; max. 1000 iterations):</p><p><b>mafft</b> <b>--retree</b> <i>2</i> <b>--maxiterate</b> <i>1000</i> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•FFT-NS-2 (fast; progressive method):</p><p><b>mafft</b> <b>--retree</b> <i>2</i> <b>--maxiterate</b> <i>0</i> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>fftns</b> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•FFT-NS-1 (very fast; recommended for &gt;2000 sequences; progressive method with a rough guide tree):</p><p><b>mafft</b> <b>--retree</b> <i>1</i> <b>--maxiterate</b> <i>0</i> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•NW-NS-i (iterative refinement method without FFT approximation; two cycles only):</p><p><b>mafft</b> <b>--retree</b> <i>2</i> <b>--maxiterate</b> <i>2</i> <b>--nofft</b> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>nwnsi</b> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•NW-NS-2 (fast; progressive method without the FFT approximation):</p><p><b>mafft</b> <b>--retree</b> <i>2</i> <b>--maxiterate</b> <i>0</i> <b>--nofft</b> <i>input</i> [&gt; <i>output</i>]</p>
<p><b>nwns</b> <i>input</i> [&gt; <i>output</i>]</p> 
<p>•NW-NS-PartTree-1 (recommended for ~10,000 to ~50,000 sequences; progressive method with the PartTree algorithm):</p><p><b>mafft</b> <b>--retree</b> <i>1</i> <b>--maxiterate</b> <i>0</i> <b>--nofft</b> <b>--parttree</b> <i>input</i> [&gt; <i>output</i>]</p> <h3>Group-to-group alignments</h3>
<p><b>mafft-profile</b> <i>group1</i> <i>group2</i> [&gt; <i>output</i>]</p><p>or:</p>
<p><b>mafft</b> <b>--maxiterate</b> <i>1000</i> <b>--seed</b> <i>group1</i> <b>--seed</b> <i>group2</i> /dev/null [&gt; <i>output</i>]</p> <h2>OPTIONS</h2> <h3>Algorithm</h3> <p><b>--auto</b></p>
<p>Automatically selects an appropriate strategy from L-INS-i, FFT-NS-i and FFT-NS-2, according to data size. Default: off (always FFT-NS-2)</p>
<p><b>--6merpair</b></p>
<p>Distance is calculated based on the number of shared 6mers. Default: on</p>
<p><b>--globalpair</b></p>
<p>All pairwise alignments are computed with the Needleman-Wunsch algorithm. More accurate but slower than --6merpair. Suitable for a set of globally alignable sequences. Applicable to up to ~200 sequences. A combination with --maxiterate 1000 is recommended (G-INS-i). Default: off (6mer distance is used)</p>
<p><b>--localpair</b></p>
<p>All pairwise alignments are computed with the Smith-Waterman algorithm. More accurate but slower than --6merpair. Suitable for a set of locally alignable sequences. Applicable to up to ~200 sequences. A combination with --maxiterate 1000 is recommended (L-INS-i). Default: off (6mer distance is used)</p>
<p><b>--genafpair</b></p>
<p>All pairwise alignments are computed with a local algorithm with the generalized affine gap cost (Altschul 1998). More accurate but slower than --6merpair. Suitable when large internal gaps are expected. Applicable to up to ~200 sequences. A combination with --maxiterate 1000 is recommended (E-INS-i). Default: off (6mer distance is used)</p>
<p><b>--fastapair</b></p>
<p>All pairwise alignments are computed with FASTA (Pearson and Lipman 1988). FASTA is required. Default: off (6mer distance is used)</p>
<p><b>--weighti</b> <i>number</i></p>
<p>Weighting factor for the consistency term calculated from pairwise alignments. Valid when either of --globalpair, --localpair, --genafpair, --fastapair or --blastpair is selected. Default: 2.7</p>
<p><b>--retree</b> <i>number</i></p>
<p>Guide tree is built <i>number</i> times in the progressive stage. Valid with 6mer distance. Default: 2</p>
<p><b>--maxiterate</b> <i>number</i></p>
<p><i>number</i> cycles of iterative refinement are performed. Default: 0</p>
<p><b>--fft</b></p>
<p>Use FFT approximation in group-to-group alignment. Default: on</p>
<p><b>--nofft</b></p>
<p>Do not use FFT approximation in group-to-group alignment. Default: off</p>
<p><b>--noscore</b></p>
<p>Alignment score is not checked in the iterative refinement stage. Default: off (score is checked)</p>
<p><b>--memsave</b></p>
<p>Use the Myers-Miller (1988) algorithm. Default: automatically turned on when the alignment length exceeds 10,000 (aa/nt).</p>
<p><b>--parttree</b></p>
<p>Use a fast tree-building method (PartTree, Katoh and Toh 2007) with the 6mer distance. Recommended for a large number (&gt; ~10,000) of sequences are input. Default: off</p>
<p><b>--dpparttree</b></p>
<p>The PartTree algorithm is used with distances based on DP. Slightly more accurate and slower than --parttree. Recommended for a large number (&gt; ~10,000) of sequences are input. Default: off</p>
<p><b>--fastaparttree</b></p>
<p>The PartTree algorithm is used with distances based on FASTA. Slightly more accurate and slower than --parttree. Recommended for a large number (&gt; ~10,000) of sequences are input. FASTA is required. Default: off</p>
<p><b>--partsize</b> <i>number</i></p>
<p>The number of partitions in the PartTree algorithm. Default: 50</p>
<p><b>--groupsize</b> <i>number</i></p>
<p>Do not make alignment larger than <i>number</i> sequences. Valid only with the --*parttree options. Default: the number of input sequences</p> <h3>Parameter</h3> <p><b>--op</b> <i>number</i></p>
<p>Gap opening penalty at group-to-group alignment. Default: 1.53</p>
<p><b>--ep</b> <i>number</i></p>
<p>Offset value, which works like gap extension penalty, for group-to-group alignment. Default: 0.123</p>
<p><b>--lop</b> <i>number</i></p>
<p>Gap opening penalty at local pairwise alignment. Valid when the --localpair or --genafpair option is selected. Default: -2.00</p>
<p><b>--lep</b> <i>number</i></p>
<p>Offset value at local pairwise alignment. Valid when the --localpair or --genafpair option is selected. Default: 0.1</p>
<p><b>--lexp</b> <i>number</i></p>
<p>Gap extension penalty at local pairwise alignment. Valid when the --localpair or --genafpair option is selected. Default: -0.1</p>
<p><b>--LOP</b> <i>number</i></p>
<p>Gap opening penalty to skip the alignment. Valid when the --genafpair option is selected. Default: -6.00</p>
<p><b>--LEXP</b> <i>number</i></p>
<p>Gap extension penalty to skip the alignment. Valid when the --genafpair option is selected. Default: 0.00</p>
<p><b>--bl</b> <i>number</i></p>
<p>BLOSUM <i>number</i> matrix (Henikoff and Henikoff 1992) is used. <i>number</i>=30, 45, 62 or 80. Default: 62</p>
<p><b>--jtt</b> <i>number</i></p>
<p>JTT PAM <i>number</i> (Jones et al. 1992) matrix is used. <i>number</i>&gt;0. Default: BLOSUM62</p>
<p><b>--tm</b> <i>number</i></p>
<p>Transmembrane PAM <i>number</i> (Jones et al. 1994) matrix is used. <i>number</i>&gt;0. Default: BLOSUM62</p>
<p><b>--aamatrix</b> <i>matrixfile</i></p>
<p>Use a user-defined AA scoring matrix. The format of <i>matrixfile</i> is the same to that of BLAST. Ignored when nucleotide sequences are input. Default: BLOSUM62</p>
<p><b>--fmodel</b></p>
<p>Incorporate the AA/nuc composition information into the scoring matrix. Default: off</p> <h3>Output</h3> <p><b>--clustalout</b></p>
<p>Output format: clustal format. Default: off (fasta format)</p>
<p><b>--inputorder</b></p>
<p>Output order: same as input. Default: on</p>
<p><b>--reorder</b></p>
<p>Output order: aligned. Default: off (inputorder)</p>
<p><b>--treeout</b></p>
<p>Guide tree is output to the <i>input</i>.tree file. Default: off</p>
<p><b>--quiet</b></p>
<p>Do not report progress. Default: off</p> <h3>Input</h3> <p><b>--nuc</b></p>
<p>Assume the sequences are nucleotide. Default: auto</p>
<p><b>--amino</b></p>
<p>Assume the sequences are amino acid. Default: auto</p>
<p><b>--seed</b> <i>alignment1</i> [<b>--seed</b> <i>alignment2</i> <b>--seed</b> <i>alignment3</i> ...]</p>
<p>Seed alignments given in <i>alignment_n</i> (fasta format) are aligned with sequences in <i>input</i>. The alignment within every seed is preserved.</p> <h2>FILES</h2> <p>Mafft stores the input sequences and other files in a temporary directory, which by default is located in <i>/tmp</i>.</p> <h2>ENVIONMENT</h2> <p><b>MAFFT_BINARIES</b></p>
<p>Indicates the location of the binary files used by mafft. By default, they are searched in <i>/usr/local/lib/mafft</i>, but on Debian systems, they are searched in <i>/usr/lib/mafft</i>.</p>
<p><b>FASTA_4_MAFFT</b></p>
<p>This variable can be set to indicate to mafft the location to the fasta34 program if it is not in the PATH.</p> <h2>SEE ALSO</h2> <p><b>mafft-homologs</b>(1)</p> <h2>REFERENCES</h2>
 <h3>In English</h3>
<p>•Katoh and Toh (Bioinformatics 23:372-374, 2007) PartTree: an algorithm to build an approximate tree from a large number of unaligned sequences (describes the PartTree algorithm).</p>

<p>•Katoh, Kuma, Toh and Miyata (Nucleic Acids Res. 33:511-518, 2005) MAFFT version 5: improvement in accuracy of multiple sequence alignment (describes [ancestral versions of] the G-INS-i, L-INS-i and E-INS-i strategies)</p>

<p>•Katoh, Misawa, Kuma and Miyata (Nucleic Acids Res. 30:3059-3066, 2002) MAFFT: a novel method for rapid multiple sequence alignment based on fast Fourier transform (describes the FFT-NS-1, FFT-NS-2 and FFT-NS-i strategies)</p> <h3>In Japanese</h3>
<p>•Katoh and Misawa (Seibutsubutsuri 46:312-317, 2006) Multiple Sequence Alignments: the Next Generation</p>

<p>•Katoh and Kuma (Kagaku to Seibutsu 44:102-108, 2006) Jissen-teki Multiple Alignment</p> <h2>AUTHORS</h2> <p><b>Kazutaka Katoh</b> &lt;kazutaka.katoh_at_aist.go.jp&gt;</p>

<dl> 
 
<dd>Wrote Mafft.</dd>
</dl>
<p><b>Charles Plessy</b> &lt;charles-debian-nospam_at_plessy.org&gt;</p>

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
