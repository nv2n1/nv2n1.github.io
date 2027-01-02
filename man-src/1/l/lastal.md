---
title: "lastal(1)"
name: "lastal"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lastal/"
description: "lastal – genome-scale comparison of biological sequences"
---

<p>lastal – genome-scale comparison of biological sequences</p> <h2>SYNOPSIS</h2>
<pre><code>lastal [options] lastdb-name fasta-sequence-file(s)</code></pre><h2>DESCRIPTION</h2>
<p>Find and align similar sequences.</p> <h3>Cosmetic options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show all options and their default settings, and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show version information, and exit</dd> 
<dt><b>-v</b></dt> 
<dd>be verbose: write messages about what lastal is doing</dd> 
<dt><b>-2</b></dt> 
<dd>paired query sequences</dd> 
<dt><b>-f</b></dt> 
<dd>output format: TAB, MAF, BlastTab, BlastTab+ (default: MAF)</dd>
</dl> <h3>E-value options (default settings):</h3>
<dl> 
<dt><b>-D</b></dt> 
<dd>query letters per random alignment (default: 1e+06)</dd> 
<dt><b>-H</b></dt> 
<dd>expected total number of random alignments for all the sequences</dd> 
<dt><b>-E</b></dt> 
<dd>max EG2: expected number of random alignments per square giga</dd>
</dl> <h3>Score options (default settings):</h3>
<dl> 
<dt><b>-r</b></dt> 
<dd>match score (2 if <b>-M</b>, else 1)</dd> 
<dt><b>-q</b></dt> 
<dd>mismatch cost (3 if <b>-M</b>, else 1)</dd> 
<dt><b>-p</b></dt> 
<dd>match/mismatch score matrix (DNA-DNA: HUMSUM, protein-protein: BLOSUM62, DNA-protein: BLOSUM80)</dd> 
<dt><b>-X</b></dt> 
<dd>N/X is ambiguous in: 0=neither sequence, 1=reference, 2=query, 3=both (0)</dd> 
<dt><b>-a</b></dt> 
<dd>gap existence cost (24 if HUMSUM, else 11 if protein reference, else 7)</dd> 
<dt><b>-b</b></dt> 
<dd>gap extension cost ( 1 if HUMSUM, else 2 if protein reference, else 1)</dd> 
<dt><b>-A</b></dt> 
<dd>insertion existence cost (a)</dd> 
<dt><b>-B</b></dt> 
<dd>insertion extension cost (b)</dd> 
<dt><b>-c</b></dt> 
<dd>unaligned residue pair cost (off)</dd> 
<dt><b>-F</b></dt> 
<dd>frameshift cost(s) (off)</dd> 
<dt><b>-x</b></dt> 
<dd>maximum score drop for preliminary gapped alignments (z)</dd> 
<dt><b>-y</b></dt> 
<dd>maximum score drop for gapless alignments (min[t*10, x])</dd> 
<dt><b>-z</b></dt> 
<dd>maximum score drop for final gapped alignments (e-1)</dd> 
<dt><b>-d</b></dt> 
<dd>minimum score for gapless alignments (min[e, 2500/n query letters per hit])</dd> 
<dt><b>-e</b></dt> 
<dd>minimum score for gapped alignments</dd>
</dl> <h3>Initial-match options (default settings):</h3>
<dl> 
<dt><b>-m</b></dt> 
<dd>maximum initial matches per query position (10)</dd> 
<dt><b>-l</b></dt> 
<dd>minimum length for initial matches (1)</dd> 
<dt><b>-L</b></dt> 
<dd>maximum length for initial matches (infinity)</dd> 
<dt><b>-k</b></dt> 
<dd>use initial matches starting at every k-th position in each query (1)</dd> 
<dt><b>-W</b></dt> 
<dd>use &quot;minimum&quot; positions in sliding windows of W consecutive positions</dd>
</dl> <h3>Miscellaneous options (default settings):</h3>
<dl> 
<dt><b>-P</b></dt> 
<dd>number of parallel threads (default: 1)</dd> 
<dt><b>-K</b></dt> 
<dd>omit alignments whose query range lies in &gt;= K others with &gt; score (off)</dd> 
<dt><b>-C</b></dt> 
<dd>omit gapless alignments in &gt;= C others with &gt; score-per-length (off)</dd> 
<dt><b>-s</b></dt> 
<dd>strand: 0=reverse, 1=forward, 2=both (2 if DNA and not lastdb <b>-S2</b>, else 1)</dd> 
<dt><b>--reverse</b></dt> 
<dd>reverse the query sequences</dd> 
<dt><b>-S</b></dt> 
<dd>use score matrix: 0=as-is, 1=on query forward strands (0)</dd> 
<dt><b>-i</b></dt> 
<dd>query batch size (64M if multi-volume, else off)</dd> 
<dt><b>-M</b></dt> 
<dd>find minimum-difference alignments (faster but cruder)</dd> 
<dt><b>-T</b></dt> 
<dd>type of alignment: 0=local, 1=overlap (default: 0)</dd> 
<dt><b>-n</b></dt> 
<dd>maximum gapless alignments per query position (infinity if m=0, else m)</dd> 
<dt><b>-N</b></dt> 
<dd>stop after the first N alignments per query strand</dd> 
<dt><b>-R</b></dt> 
<dd>lowercase &amp; simple-sequence options (the same as was used by lastdb)</dd> 
<dt><b>-U</b></dt> 
<dd>maximum tandem repeat unit length (100 if <b>--codon</b> else same as lastdb)</dd> 
<dt><b>-u</b></dt> 
<dd>mask lowercase during extensions: 0=never, 1=gapless, 2=gapless+postmask, 3=always (2 if lastdb <b>-c</b> and Q!=pssm, else 0)</dd> 
<dt><b>-w</b></dt> 
<dd>suppress repeats inside exact matches, offset by &lt;= this distance (1000)</dd> 
<dt><b>-G</b></dt> 
<dd>genetic code (default: 1)</dd> 
<dt><b>-t</b></dt> 
<dd>'temperature' for calculating probabilities (1/lambda)</dd> 
<dt><b>-g</b></dt> 
<dd>'gamma' parameter for gamma-centroid and LAMA (default: 1)</dd> 
<dt><b>-j</b></dt> 
<dd>output type: 0=match counts, 1=gapless, 2=redundant gapped, 3=gapped,</dd>
<dd>4=column ambiguity estimates, 5=gamma-centroid, 6=LAMA, 7=expected counts (default: 3)</dd></dl>
<dl> 
<dt><b>-J</b></dt> 
<dd>score type: 0=ordinary, 1=full (1 for new-style frameshifts, else 0)</dd> 
<dt><b>-Q</b></dt> 
<dd>input format: fastx, keep, sanger, solexa, illumina, prb, pssm</dd>
<dd>(default: fasta)</dd></dl> <h3>Split options:</h3>
<dl> 
<dt><b>--split</b></dt> 
<dd>do split alignment</dd> 
<dt><b>--splice</b></dt> 
<dd>do spliced alignment</dd> 
<dt><b>--split-f</b>=<i>FMT</i></dt> 
<dd>output format: MAF, MAF+</dd> 
<dt><b>--split-d</b>=<i>D</i></dt> 
<dd>RNA direction: 0=reverse, 1=forward, 2=mixed (default: 1)</dd> 
<dt><b>--split-c</b>=<i>PROB</i></dt> 
<dd>cis-splice probability per base (default: 0.004)</dd> 
<dt><b>--split-t</b>=<i>PROB</i></dt> 
<dd>trans-splice probability per base (default: 1e-05)</dd> 
<dt><b>--split-M</b>=<i>MEAN</i></dt> 
<dd>mean of ln[intron length] (default: 7.0)</dd> 
<dt><b>--split-S</b>=<i>SDEV</i></dt> 
<dd>standard deviation of ln[intron length] (default: 1.7)</dd> 
<dt><b>--split-m</b>=<i>PROB</i></dt> 
<dd>maximum mismap probability (default: 1.0)</dd> 
<dt><b>--split-s</b>=<i>INT</i></dt> 
<dd>minimum alignment score (default: e OR e+t*ln[100])</dd> 
<dt><b>--split-n</b></dt> 
<dd>write original, not split, alignments</dd> 
<dt><b>--split-b</b>=<i>B</i></dt> 
<dd>maximum memory (default: 8T for split, 8G for spliced)</dd>
</dl>
