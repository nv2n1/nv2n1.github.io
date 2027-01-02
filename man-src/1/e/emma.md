---
title: "emma(1)"
name: "emma"
section: "1"
letter: "e"
url: "/docs/linux/man/1-emma/"
description: "emma – Multiple sequence alignment (ClustalW wrapper)"
---

<p>emma – Multiple sequence alignment (ClustalW wrapper)</p> <h2>SYNOPSIS</h2>
<p>emma -sequence seqall [-onlydend toggle] -dend toggle -dendfile infile [-slow toggle] -pwmatrix list -pwdnamatrix list -usermatrix variable -pairwisedatafile infile -matrix list -usermamatrix variable -dnamatrix list -umamatrix variable -mamatrixfile infile -pwgapopen float -pwgapextend float -ktup integer -gapw integer -topdiags integer -window integer -nopercent boolean [-gapopen float] [-gapextend float] [-endgaps boolean] [-gapdist integer] -norgap boolean -hgapres string -nohgap boolean [-maxdiv integer] -outseq seqoutset -dendoutfile outfile</p><p>emma -help</p><h2>DESCRIPTION</h2>
<p><b>emma</b> is a command line program from EMBOSS (“the European Molecular Biology Open Software Suite”). It is part of the &quot;Alignment:Multiple&quot; command group(s).</p> <h2>OPTIONS</h2> <h3>Input section</h3>
<p><b>-sequence</b> <i>seqall</i></p>

<p><b>-onlydend</b> <i>toggle</i></p>
<p>Default value: N</p>
<p><b>-dend</b> <i>toggle</i></p>
<p>Default value: N</p>
<p><b>-dendfile</b> <i>infile</i></p>

<p><b>-slow</b> <i>toggle</i></p>
<p>A distance is calculated between every pair of sequences and these are used to construct the dendrogram which guides the final multiple alignment. The scores are calculated from separate pairwise alignments. These can be calculated using 2 methods: dynamic programming (slow but accurate) or by the method of Wilbur and Lipman (extremely fast but approximate). The slow-accurate method is fine for short sequences but will be VERY SLOW for many (e.g. &gt;100) long (e.g. &gt;1000 residue) sequences. Default value: Y</p> <h3>Pairwise align options</h3>
<p><b>-pwmatrix</b> <i>list</i></p>
<p>The scoring table which describes the similarity of each amino acid to each other. There are three 'in-built' series of weight matrices offered. Each consists of several matrices which work differently at different evolutionary distances. To see the exact details, read the documentation. Crudely, we store several matrices in memory, spanning the full range of amino acid distance (from almost identical sequences to highly divergent ones). For very similar sequences, it is best to use a strict weight matrix which only gives a high score to identities and the most favoured conservative substitutions. For more divergent sequences, it is appropriate to use 'softer' matrices which give a high score to many other frequent substitutions. 1) BLOSUM (Henikoff). These matrices appear to be the best available for carrying out data base similarity (homology searches). The matrices used are: Blosum80, 62, 45 and 30. 2) PAM (Dayhoff). These have been extremely widely used since the late '70s. We use the PAM 120, 160, 250 and 350 matrices. 3) GONNET . These matrices were derived using almost the same procedure as the Dayhoff one (above) but are much more up to date and are based on a far larger data set. They appear to be more sensitive than the Dayhoff series. We use the GONNET 40, 80, 120, 160, 250 and 350 matrices. We also supply an identity matrix which gives a score of 1.0 to two identical amino acids and a score of zero otherwise. This matrix is not very useful. Default value: b</p>
<p><b>-pwdnamatrix</b> <i>list</i></p>
<p>The scoring table which describes the scores assigned to matches and mismatches (including IUB ambiguity codes). Default value: i</p>
<p><b>-usermatrix</b> <i>variable</i></p>

<p><b>-pairwisedatafile</b> <i>infile</i></p>
 <h3>Matrix options</h3>
<p><b>-matrix</b> <i>list</i></p>
<p>This gives a menu where you are offered a choice of weight matrices. The default for proteins is the PAM series derived by Gonnet and colleagues. Note, a series is used! The actual matrix that is used depends on how similar the sequences to be aligned at this alignment step are. Different matrices work differently at each evolutionary distance. There are three 'in-built' series of weight matrices offered. Each consists of several matrices which work differently at different evolutionary distances. To see the exact details, read the documentation. Crudely, we store several matrices in memory, spanning the full range of amino acid distance (from almost identical sequences to highly divergent ones). For very similar sequences, it is best to use a strict weight matrix which only gives a high score to identities and the most favoured conservative substitutions. For more divergent sequences, it is appropriate to use 'softer' matrices which give a high score to many other frequent substitutions. 1) BLOSUM (Henikoff). These matrices appear to be the best available for carrying out data base similarity (homology searches). The matrices used are: Blosum80, 62, 45 and 30. 2) PAM (Dayhoff). These have been extremely widely used since the late '70s. We use the PAM 120, 160, 250 and 350 matrices. 3) GONNET . These matrices were derived using almost the same procedure as the Dayhoff one (above) but are much more up to date and are based on a far larger data set. They appear to be more sensitive than the Dayhoff series. We use the GONNET 40, 80, 120, 160, 250 and 350 matrices. We also supply an identity matrix which gives a score of 1.0 to two identical amino acids and a score of zero otherwise. This matrix is not very useful. Alternatively, you can read in your own (just one matrix, not a series). Default value: b</p>
<p><b>-usermamatrix</b> <i>variable</i></p>

<p><b>-dnamatrix</b> <i>list</i></p>
<p>This gives a menu where a single matrix (not a series) can be selected. Default value: i</p>
<p><b>-umamatrix</b> <i>variable</i></p>

<p><b>-mamatrixfile</b> <i>infile</i></p>
 <h3>Additional section</h3> <h3>Slow align options</h3>
<p><b>-pwgapopen</b> <i>float</i></p>
<p>The penalty for opening a gap in the pairwise alignments. Default value: 10.0</p>
<p><b>-pwgapextend</b> <i>float</i></p>
<p>The penalty for extending a gap by 1 residue in the pairwise alignments. Default value: 0.1</p> <h3>Fast align options</h3>
<p><b>-ktup</b> <i>integer</i></p>
<p>This is the size of exactly matching fragment that is used. INCREASE for speed (max= 2 for proteins; 4 for DNA), DECREASE for sensitivity. For longer sequences (e.g. &gt;1000 residues) you may need to increase the default. Default value: @($(acdprotein)?1:2)</p>
<p><b>-gapw</b> <i>integer</i></p>
<p>This is a penalty for each gap in the fast alignments. It has little affect on the speed or sensitivity except for extreme values. Default value: @($(acdprotein)?3:5)</p>
<p><b>-topdiags</b> <i>integer</i></p>
<p>The number of k-tuple matches on each diagonal (in an imaginary dot-matrix plot) is calculated. Only the best ones (with most matches) are used in the alignment. This parameter specifies how many. Decrease for speed; increase for sensitivity. Default value: @($(acdprotein)?5:4)</p>
<p><b>-window</b> <i>integer</i></p>
<p>This is the number of diagonals around each of the 'best' diagonals that will be used. Decrease for speed; increase for sensitivity. Default value: @($(acdprotein)?5:4)</p>
<p><b>-nopercent</b> <i>boolean</i></p>
<p>Default value: N</p> <h3>Gap options</h3>
<p><b>-gapopen</b> <i>float</i></p>
<p>The penalty for opening a gap in the alignment. Increasing the gap opening penalty will make gaps less frequent. Default value: 10.0</p>
<p><b>-gapextend</b> <i>float</i></p>
<p>The penalty for extending a gap by 1 residue. Increasing the gap extension penalty will make gaps shorter. Terminal gaps are not penalised. Default value: 5.0</p>
<p><b>-endgaps</b> <i>boolean</i></p>
<p>End gap separation: treats end gaps just like internal gaps for the purposes of avoiding gaps that are too close (set by 'gap separation distance'). If you turn this off, end gaps will be ignored for this purpose. This is useful when you wish to align fragments where the end gaps are not biologically meaningful. Default value: Y</p>
<p><b>-gapdist</b> <i>integer</i></p>
<p>Gap separation distance: tries to decrease the chances of gaps being too close to each other. Gaps that are less than this distance apart are penalised more than other gaps. This does not prevent close gaps; it makes them less frequent, promoting a block-like appearance of the alignment. Default value: 8</p>
<p><b>-norgap</b> <i>boolean</i></p>
<p>Residue specific penalties: amino acid specific gap penalties that reduce or increase the gap opening penalties at each position in the alignment or sequence. As an example, positions that are rich in glycine are more likely to have an adjacent gap than positions that are rich in valine. Default value: N</p>
<p><b>-hgapres</b> <i>string</i></p>
<p>This is a set of the residues 'considered' to be hydrophilic. It is used when introducing Hydrophilic gap penalties. Default value: GPSNDQEKR</p>
<p><b>-nohgap</b> <i>boolean</i></p>
<p>Hydrophilic gap penalties: used to increase the chances of a gap within a run (5 or more residues) of hydrophilic amino acids; these are likely to be loop or random coil regions where gaps are more common. The residues that are 'considered' to be hydrophilic are set by '-hgapres'. Default value: N</p>
<p><b>-maxdiv</b> <i>integer</i></p>
<p>This switch, delays the alignment of the most distantly related sequences until after the most closely related sequences have been aligned. The setting shows the percent identity level required to delay the addition of a sequence; sequences that are less identical than this level to any other sequences will be aligned later. Default value: 30</p> <h3>Output section</h3>
<p><b>-outseq</b> <i>seqoutset</i></p>

<p><b>-dendoutfile</b> <i>outfile</i></p>
 <h2>BUGS</h2>
<p>Bugs can be reported to the Debian Bug Tracking system (http://bugs.debian.org/emboss), or directly to the EMBOSS developers (http://sourceforge.net/tracker/?group_id=93650&amp;atid=605031).</p> <h2>SEE ALSO</h2>
<p>emma is fully documented via the <b>tfm</b>(1) system.</p> <h2>AUTHOR</h2>
<p><b>Debian Med Packaging Team</b> &lt;debian-med-packaging@lists.alioth.debian.org&gt;</p>
<p>Wrote the script used to autogenerate this manual page.</p> <h2>COPYRIGHT</h2>
<p>This manual page was autogenerated from an Ajax Control Definition of the EMBOSS package. It can be redistributed under the same terms as EMBOSS itself.</p>
