---
title: "pp_simScore(1)"
name: "pp_simscore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pp_simscore/"
description: "pp_simScore – print similarity and alignments for block-profile and protein sequence on the standard output"
---

<p>pp_simScore – print similarity and alignments for block-profile and protein sequence on the standard output</p> <h2>SYNOPSIS</h2>
<pre><code>pp_simScore [OPTIONS] --fasta=protein-sequence-file --prfl=protein-profile-file</code></pre><h2>DESCRIPTION</h2>
<p>Algorithm for calculating the similarity score and the optimal alignments of a block-profile and a protein sequence. The algorithm can optional take intron positions into account. Print to standard output.</p> <h2>OPTIONS</h2> <h3>Mandatory options</h3>
<p><b>-f</b>, <b>--fasta</b>=<i>file</i></p>
<p>Protein sequence file in FASTA format.
<br/>
It may contain an optional [Intron] section. This section denotes the intron positions in the protein sequence, which are specified as list of (j, f), where j is the index of the amino acid after witch the intron immediately occurs. The indices range from 0 to m - 1 if the protein sequence has a length of m.</p>
 <pre>    &gt;protein sequence header
    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    XXXXXXX protein sequence XXXXXXXXXXX
    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    [Introns]
    # index of the position after which an intron occurs | residual nucleotides before the intron
    2 0
    5 1
    30 2
    104 1</pre> <p><b>-p</b>, <b>--prfl</b>= <i>file</i></p>
<p>The block profile file has to have following structure:</p>
 <pre>    [dist]
    min    max
    [block]
    B
    [intron profile]
    w
    inter-block_profile_list
    intra-block_profile_list</pre>  <pre>This structure can be repeated in this file. The file has to end either
in a [dist] section or a [dist] and than [intron profile] section.
The [intron profile] sections are optional.</pre>  <pre>    [dist] explanation:
    min, max denote the distance interval of an inter-block section
    [block] explanation:
    B denotes a (20 x t) matrix for a block of t of the block-profile
    [intron profile] explanation:
    an intron profile describes the positions and frequencies of introns in and
    before the associated block
    w: number of protein family members used to build the intron profile
    inter-block_profile_list: list of (h, v),
    where   h denotes the number of introns which occurred within a family member,
            v the number of family members which have this number of introns
    intra-block_profile_list: list (s, f, v),
    where   s denotes the index of the position in the block after which an intron occurs,
            f denotes the number of nucleotides which are left before the intron (0,1,2)
            v the number of family members which have an intron at that position</pre> <h3>Additional options</h3>
<p><b>-g</b>, <b>--gap_inter</b>=<i>float</i></p>
<p>Gap costs for an alignment column that is a gap in an inter-block section. Default Value: -5.0</p>
<p><b>-b</b>, <b>--gap_intra</b>=<i>float</i></p>
<p>Gap costs for an alignment column that is a gap in a block. Default Value: -50.0</p>
<p><b>-r</b>, <b>--gap_intron</b>=<i>float</i></p>
<p>Gap costs for an gap in intron positions. Default Value: -5.0</p>
<p><b>-e</b>, <b>--epsilon_intron</b>=<i>float</i></p>
<p>Pseudocount parameter epsilon1, the pseudocount is added to a relative intron frequency v/w with (v+epsilon1)/(w+epsilon1+epsilon2). Default Value: 0.0000001</p>
<p><b>-n</b>, <b>--epsilon_noIntron</b>=<i>float</i></p>
<p>Pseudocount parameter epsilon2, the pseudocount is added to a relative intron frequency v/w with (v+epsilon1)/(w+epsilon1+epsilon2). Default Value: 0.1</p>
<p><b>-i</b>, <b>--intron_weight_intra</b>=<i>float</i></p>
<p>Value that is added to an intron score for a match of intron positions in a block. Default Value: 5.0</p>
<p><b>-t</b>, <b>--intron_weight_inter</b>=<i>float</i></p>
<p>Value that is added to an intron score for a match of intron positions in an inter-block. Default Value: 5.0</p>
<p><b>-a</b>, <b>--alignment</b>=<i>number</i></p>
<p>Number of optimal alignments that are computed. Default Value: 1</p>
<p><b>-o</b>, <b>--out</b>=<i>format</i></p> <p>Denotes the output format, the following output options are implemented:</p> <p><b>score</b></p>
<p>output is the similarity score</p>
<p><b>matrix</b></p>
<p>output are similarity matrix and similarity score</p>
<p><b>alignment</b></p>
<p>output are the computed alignments as</p>
<p>•Alignment representation of P as symbols of {AminoAcid, gap symbol or number of amino acids in inter-block}</p>

<p>•Alignment representation of argmax of B as symbols of {argmax AminoAcid for aligned block column, gap symbol or inter-block length}</p>

<p>•Frequency of amino acid of P in aligned block column of B, if alignment type is a match</p> <p><b>matrix+alignment</b></p>
<p>output are similarity matrix, similarity score and the computed alignments in the format described above</p>
<p><b>db</b></p>
<p>output are the computed alignment as list of alignment frames, an element of the list consists of:</p>
<p>•starting position of the first amino acid of the protein sequence that is included in the alignment frame</p>

<p>•block number in which the alignment frame is located</p>

<p>•index of the first block column that is included in the alignment frame</p>

<p>•length of the frame (number of alignment columns)</p>

<p>•alignment type: 'm', 's'. 'p' or '-'</p> <p><b>bp</b></p>
<p>output is a list of translations from the index of a block to the number of the block in the .prfl file</p>
<p><b>consents</b></p>
<p>output is the average of the argmax of the block columns for the complete profile</p>
<p><b>interblock</b></p>
<p>output is a list of all inter-block distance intervals</p><p>:</p>
<p>Default Value: <b>score</b></p> <p><b>-h</b>, <b>--help</b></p>
<p>Produce help message.</p> <h2>EXAMPLE</h2> <pre>pp_simScore --fasta=EDW03868.1.fa --prfl=EOG09150290.prfl --out=alignment</pre> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer, L. Romoth and L.Gabriel.</p>
