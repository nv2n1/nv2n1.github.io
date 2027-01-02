---
title: "clustalw(1)"
name: "clustalw"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clustalw/"
description: "clustalw – Multiple alignment of nucleic acid and protein sequences"
---

<p>clustalw – Multiple alignment of nucleic acid and protein sequences</p> <h2>SYNOPSIS</h2>
<p>clustalw [-infile] file.ext [OPTIONS]</p><p>clustalw [-help | -fullhelp]</p><h2>DESCRIPTION</h2>
<p>Clustal W is a general purpose multiple alignment program for DNA or proteins.</p>
<p>The program performs simultaneous alignment of many nucleotide or amino acid sequences. It is typically run interactively, providing a menu and an online help. If you prefer to use it in command-line (batch) mode, you will have to give several options, the minimum being <b>-infile</b>.</p> <h2>OPTIONS</h2> <h3>DATA (sequences)</h3>
<p><b> -infile=</b><b></b><i>file.ext</i><b> </b></p>
<p>Input sequences.</p>
<p><b> -profile1=</b><b></b><i>file.ext</i><b> and -profile2=</b><b></b><i>file.ext</i><b> </b></p>
<p>Profiles (old alignment)</p> <h3>VERBS (do things)</h3>
<p><b>-options</b></p>
<p>List the command line parameters.</p>
<p><b>-help or -check</b></p>
<p>Outline the command line params.</p>
<p><b>-fullhelp</b></p>
<p>Output full help content.</p>
<p><b>-align</b></p>
<p>Do full multiple alignment.</p>
<p><b>-tree</b></p>
<p>Calculate NJ tree.</p>
<p><b>-pim</b></p>
<p>Output percent identity matrix (while calculating the tree).</p>
<p><b> -bootstrap</b><b></b><i>=n</i><b> </b></p>
<p>Bootstrap a NJ tree (<i>n</i>= number of bootstraps; def. = 1000).</p>
<p><b>-convert</b></p>
<p>Output the input sequences in a different file format.</p> <h3>PARAMETERS (set things)</h3>
<p><b>General settings:</b> <br/>
</p> <p><b>-interactive</b></p>
<p>Read command line, then enter normal interactive menus.</p>
<p><b>-quicktree</b></p>
<p>Use FAST algorithm for the alignment guide tree.</p>
<p><b>-type=</b></p>
<p><i>PROTEIN</i> or <i>DNA</i> sequences.</p>
<p><b>-negative</b></p>
<p>Protein alignment with negative values in matrix.</p>
<p><b>-outfile=</b></p>
<p>Sequence alignment file name.</p>
<p><b>-output=</b></p>
<p><i>GCG</i>, <i>GDE</i>, <i>PHYLIP</i>, <i>PIR</i> or <i>NEXUS</i>.</p>
<p><b>-outputorder=</b></p>
<p><i>INPUT</i> or <i>ALIGNED</i></p>
<p><b>-case</b></p>
<p><i>LOWER</i> or <i>UPPER</i> (for GDE output only).</p>
<p><b>-seqnos=</b></p>
<p><i>OFF</i> or <i>ON</i> (for Clustal output only).</p>
<p><b>-seqnos_range=</b></p>
<p><i>OFF</i> or <i>ON</i> (NEW: for all output formats).</p>
<p><b>-range=</b><b></b><i>m</i><b>,</b><b></b><i>n</i></p>
<p>Sequence range to write starting <i>m</i> to <i>m</i>+<i>n</i>.</p>
<p><b>-maxseqlen=</b><b></b><i>n</i></p>
<p>Maximum allowed input sequence length.</p>
<p><b>-quiet</b></p>
<p>Reduce console output to minimum.</p>
<p><b>-stats=</b><b></b><i>file</i></p>
<p>Log some alignments statistics to <i>file</i>.</p> <p><b>Fast Pairwise Alignments:</b> <br/>
</p> <p><b>-ktuple=</b><b></b><i>n</i></p>
<p>Word size.</p>
<p><b>-topdiags=</b><b></b><i>n</i></p>
<p>Number of best diags.</p>
<p><b>-window=</b><b></b><i>n</i></p>
<p>Window around best diags.</p>
<p><b>-pairgap=</b><b></b><i>n</i></p>
<p>Gap penalty.</p>
<p><b>-score</b></p>
<p><i>PERCENT</i> or <i>ABSOLUTE</i>.</p> <p><b>Slow Pairwise Alignments:</b> <br/>
</p> <p><b>-pwmatrix=</b></p>
<p>:Protein weight matrix=<i>BLOSUM</i>, <i>PAM</i>, <i>GONNET</i>, <i>ID</i> or <i>filename</i></p>
<p><b>-pwdnamatrix=</b></p>
<p>DNA weight matrix=<i>BLOSUM</i>IUB, <i>BLOSUM</i>CLUSTALW or <i>BLOSUM</i>filename.</p>
<p><b>-pwgapopen=</b><b></b><i>f</i></p>
<p>Gap opening penalty.</p>
<p><b>-pwgapext=</b><b></b><i>f</i></p>
<p>Gap extension penalty.</p> <p><b>Multiple Alignments:</b> <br/>
</p> <p><b>-newtree=</b></p>
<p>File for new guide tree.</p>
<p><b>-usetree=</b></p>
<p>File for old guide tree.</p>
<p><b>-matrix=</b></p>
<p>Protein weight matrix=<i>BLOSUM</i>, <i>PAM</i>, <i>GONNET</i>, <i>ID</i> or <i>filename</i>.</p>
<p><b>-dnamatrix=</b></p>
<p>DNA weight matrix=<i>IUB</i>, <i>CLUSTALW</i> or <i>filename</i>.</p>
<p><b>-gapopen=</b><b></b><i>f</i></p>
<p>Gap opening penalty.</p>
<p><b>-gapext=</b><b></b><i>f</i></p>
<p>Gap extension penalty.</p>
<p><b>-engaps</b></p>
<p>No end gap separation pen.</p>
<p><b>-gapdist=</b><b></b><i>n</i></p>
<p>Gap separation pen. range.</p>
<p><b>-nogap</b></p>
<p>Residue-specific gaps off.</p>
<p><b>-nohgap</b></p>
<p>Hydrophilic gaps off.</p>
<p><b>-hgapresidues=</b></p>
<p>List hydrophilic res.</p>
<p><b>-maxdiv=</b><b></b><i>n</i></p>
<p>Percent identity for delay.</p>
<p><b>-type=</b></p>
<p><i>PROTEIN</i> or <i>DNA</i></p>
<p><b>-transweight=</b><b></b><i>f</i></p>
<p>Transitions weighting.</p>
<p><b>-iteration=</b></p>
<p><i>NONE</i> or <i>TREE</i> or <i>ALIGNMENT</i>.</p>
<p><b>-numiter=</b><b></b><i>n</i></p>
<p>Maximum number of iterations to perform.</p> <p><b>Profile Alignments:</b> <br/>
</p> <p><b>-profile</b></p>
<p>Merge two alignments by profile alignment.</p>
<p><b>-newtree1=</b></p>
<p>File for new guide tree for profile1.</p>
<p><b>-newtree2=</b></p>
<p>File for new guide tree for profile2.</p>
<p><b>-usetree1=</b></p>
<p>File for old guide tree for profile1.</p>
<p><b>-usetree2=</b></p>
<p>File for old guide tree for profile2.</p> <p><b>Sequence to Profile Alignments:</b> <br/>
</p> <p><b>-sequences</b></p>
<p>Sequentially add profile2 sequences to profile1 alignment.</p>
<p><b>-newtree=</b></p>
<p>File for new guide tree.</p>
<p><b>-usetree=</b></p>
<p>File for old guide tree.</p> <p><b>Structure Alignments:</b> <br/>
</p> <p><b>-nosecstr1</b></p>
<p>Do not use secondary structure-gap penalty mask for profile 1.</p>
<p><b>-nosecstr2</b></p>
<p>Do not use secondary structure-gap penalty mask for profile 2.</p>
<p><b>-secstrout=</b><b></b><i>STRUCTURE</i><b> or </b><b></b><i>MASK</i><b> or </b><b></b><i>BOTH</i><b> or </b><b></b><i>NONE</i></p>
<p>Output in alignment file.</p>
<p><b>-helixgap=</b><b></b><i>n</i></p>
<p>Gap penalty for helix core residues.</p>
<p><b>-strandgap=</b><b></b><i>n</i></p>
<p>Gap penalty for strand core residues.</p>
<p><b>loopgap=</b><b></b><i>n</i></p>
<p>Gap penalty for loop regions.</p>
<p><b>-terminalgap=</b><b></b><i>n</i></p>
<p>Gap penalty for structure termini.</p>
<p><b>-helixendin=</b><b></b><i>n</i></p>
<p>Number of residues inside helix to be treated as terminal.</p>
<p><b>-helixendout=</b><b></b><i>n</i></p>
<p>Number of residues outside helix to be treated as terminal.</p>
<p><b>-strandendin=</b><b></b><i>n</i></p>
<p>Number of residues inside strand to be treated as terminal.</p>
<p><b>-strandendout=</b><b></b><i>n</i></p>
<p>Number of residues outside strand to be treated as terminal.</p> <p><b>Trees:</b> <br/>
</p> <p><b>-outputtree=</b><b></b><i>nj</i><b> OR </b><b></b><i>phylip</i><b> OR </b><b></b><i>dist</i><b> OR </b><b></b><i>nexus</i></p>

<p><b>-seed=</b><b></b><i>n</i></p>
<p>Seed number for bootstraps.</p>
<p><b>-kimura</b></p>
<p>Use Kimura's correction.</p>
<p><b>-tossgaps</b></p>
<p>Ignore positions with gaps.</p>
<p><b>-bootlabels=</b><b></b><i>node</i></p>
<p>Position of bootstrap values in tree display.</p>
<p><b>-clustering=</b></p>
<p>NJ or UPGMA.</p> <h2>BUGS</h2>
<p>The Clustal bug tracking system can be found at <b>http://bioinf.ucd.ie/bugzilla/buglist.cgi?quicksearch=clustal</b>.</p> <h2>SEE ALSO</h2>
<p><b>clustalx</b>(1).</p> <h2>REFERENCES</h2>
<p>•Larkin MA, Blackshields G, Brown NP, Chenna R, McGettigan PA, McWilliam H, Valentin F, Wallace IM, Wilm A, Lopez R, Thompson JD, Gibson TJ, Higgins DG. (2007). <b>Clustal W and Clustal X version 2.0.</b>[1] Bioinformatics, 23, 2947-2948.</p>

<p>•Chenna R, Sugawara H, Koike T, Lopez R, Gibson TJ, Higgins DG, Thompson JD. (2003). <b>Multiple sequence alignment with the Clustal series of programs.</b>[2] Nucleic Acids Res., 31, 3497-3500.</p>

<p>•Jeanmougin F, Thompson JD, Gouy M, Higgins DG, Gibson TJ. (1998). <b>Multiple sequence alignment with Clustal X</b>[3]. Trends Biochem Sci., 23, 403-405.</p>

<p>•Thompson JD, Gibson TJ, Plewniak F, Jeanmougin F, Higgins DG. (1997). <b>The CLUSTAL_X windows interface: flexible strategies for multiple sequence alignment aided by quality analysis tools.</b>[4] Nucleic Acids Res., 25, 4876-4882.</p>

<p>•Higgins DG, Thompson JD, Gibson TJ. (1996). <b>Using CLUSTAL for multiple sequence alignments.</b>[5] Methods Enzymol., 266, 383-402.</p>

<p>•Thompson JD, Higgins DG, Gibson TJ. (1994). <b>CLUSTAL W: improving the sensitivity of progressive multiple sequence alignment through sequence weighting, position-specific gap penalties and weight matrix choice.</b>[6] Nucleic Acids Res., 22, 4673-4680.</p>

<p>•Higgins DG. (1994). <b>CLUSTAL V: multiple alignment of DNA and protein sequences.</b>[7] Methods Mol Biol., 25, 307-318</p>

<p>•Higgins DG, Bleasby AJ, Fuchs R. (1992). <b>CLUSTAL V: improved software for multiple sequence alignment.</b>[8] Comput. Appl. Biosci., 8, 189-191.</p>

<p>•Higgins,D.G. and Sharp,P.M. (1989). <b>Fast and sensitive multiple sequence alignments on a microcomputer.</b>[9] Comput. Appl. Biosci., 5, 151-153.</p>

<p>•Higgins,D.G. and Sharp,P.M. (1988). <b>CLUSTAL: a package for performing multiple sequence alignment on a microcomputer.</b>[10] Gene, 73, 237-244.</p> <h2>AUTHORS</h2>
<p><b>Des Higgins</b></p>
<p>Copyright holder for Clustal.</p>
<p><b>Julie Thompson</b></p>
<p>Copyright holder for Clustal.</p>
<p><b>Toby Gibson</b></p>
<p>Copyright holder for Clustal.</p>
<p><b>Charles Plessy</b> &lt;plessy@debian.org&gt;</p>
<p>Prepared this manpage in DocBook XML for the Debian distribution.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1988–2010 Des Higgins, Julie Thompson &amp; Toby Giboson (Clustal) <br/> Copyright © 2008–2010 Charles Plessy (This manpage) <br/>
</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this program. If not, see http://www.gnu.org/licenses/, or on Debian systems, /usr/share/common-licenses/LGPL-3.</p>
<p>This manual page and its XML source can be used, modified, and redistributed as if it were in public domain.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clustal W and Clustal X version 2.0.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/17846036</p>
<dl> 
<dt> 2.</dt> 
<dd>Multiple sequence alignment with the Clustal series of programs.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/12824352</p>
<dl> 
<dt> 3.</dt> 
<dd>Multiple sequence alignment with Clustal X</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/9810230</p>
<dl> 
<dt> 4.</dt> 
<dd>The CLUSTAL_X windows interface: flexible strategies for multiple sequence alignment aided by quality analysis tools.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/9396791</p>
<dl> 
<dt> 5.</dt> 
<dd>Using CLUSTAL for multiple sequence alignments.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/8743695</p>
<dl> 
<dt> 6.</dt> 
<dd>CLUSTAL W: improving the sensitivity of progressive multiple sequence alignment through sequence weighting, position-specific gap penalties and weight matrix choice.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/7984417</p>
<dl> 
<dt> 7.</dt> 
<dd>CLUSTAL V: multiple alignment of DNA and protein sequences.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/8004173</p>
<dl> 
<dt> 8.</dt> 
<dd>CLUSTAL V: improved software for multiple sequence alignment.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/1591615</p>
<dl> 
<dt> 9.</dt> 
<dd>Fast and sensitive multiple sequence alignments on a microcomputer.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/2720464</p>
<dl> 
<dt>10.</dt> 
<dd>CLUSTAL: a package for performing multiple sequence alignment on a microcomputer.</dd>
</dl>
<p>http://www.ncbi.nlm.nih.gov/pubmed/3243435</p>
