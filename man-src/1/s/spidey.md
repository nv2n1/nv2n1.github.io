---
title: "spidey(1)"
name: "spidey"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spidey/"
description: "spidey – align mRNA sequences to a genome"
---

<p>spidey – align mRNA sequences to a genome</p> <h2>SYNOPSIS</h2>
<pre><code>spidey [-] [-F N] [-G] [-L N] [-M filename] [-N filename] [-R filename] [-S p/m] [-T N] [-X] [-a filename] [-c N] [-d] [-e X] [-f X] [-g X] -i filename [-j] [-k filename] [-l N] -m filename [-n N] [-o str] [-p N] [-r c/d/m/p/v] [-s] [-t filename] [-u] [-w]</code></pre><h2>DESCRIPTION</h2>
<p><b>spidey</b> is a tool for aligning one or more mRNA sequences to a given genomic sequence. <b>spidey</b> was written with two main goals in mind: find good alignments regardless of intron size; and avoid getting confused by nearby pseudogenes and paralogs. Towards the first goal, <b>spidey</b> uses BLAST and Dot View (another local alignment tool) to find its alignments; since these are both local alignment tools, <b>spidey</b> does not intrinsically favor shorter or longer introns and has no maximum intron size. To avoid mistakenly including exons from paralogs and pseudogenes, <b>spidey</b> first defines windows on the genomic sequence and then performs the mRNA-to-genomic alignment separately within each window. Because of the way the windows are constructed, neighboring paralogs or pseudogenes should be in separate windows and should not be included in the final spliced alignment.</p> <h3>Initial alignments and construction of genomic windows</h3>
<p><b>spidey</b> takes as input a single genomic sequence and a set of mRNA accessions or FASTA sequences. All processing is done one mRNA sequence at a time. The first step for each mRNA sequence is a high-stringency BLAST against the genomic sequence. The resulting hits are analyzed to find the genomic windows.</p>
<p>The BLAST alignments are sorted by score and then assigned into windows by a recursive function which takes the first alignment and then goes down the alignment list to find all alignments that are consistent with the first (same strand of mRNA, both the mRNA and genomic coordinates are nonoverlapping and linearly consistent). On subsequent passes, the remaining alignments are examined and are put into their own nonoverlapping, consistent windows, until no alignments are left. Depending on how many gene models are desired, the top <i>n</i> windows are chosen to go on to the next step and the others are deleted.</p> <h3>Aligning in each window</h3>
<p>Once the genomic windows are constructed, the initial BLAST alignments are freed and another BLAST search is performed, this time with the entire mRNA against the genomic region defined by the window, and at a lower stringency than the initial search. <b>spidey</b> then uses a greedy algorithm to generate a high-scoring, nonoverlapping subset of the alignments from the second BLAST search. This consistent set is analyzed carefully to make sure that the entire mRNA sequence is covered by the alignments. When gaps are found between the alignments, the appropriate region of genomic sequence is searched against the missing mRNA, first using a very low-stringency BLAST and, if the BLAST fails to find a hit, using DotView functions to locate the alignment. When gaps are found at the ends of the alignments, the BLAST and DotView searches are actually allowed to extend past the boundaries of the window. If the 3' end of the mRNA does not align completely, it is first examined for the presence of a poly(A) tail. No attempt is made to align the portion of the mRNA that seems to be a poly(A) tail; sometimes there is a poly(A) tail that does align to the genomic sequence, and these are noted because they indicate the possibility of a pseudogene.</p>
<p>Now that the mRNA is completely covered by the set of alignments, the boundaries of the alignments (there should be one alignment per exon now) are adjusted so that the alignments abut each other precisely and so that they are adjacent to good splice donor and acceptor sites. Most commonly, two adjacent exons' alignments overlap by as much as 20 or 30 base pairs on the mRNA sequence. The true exon boundary may lie anywhere within this overlap, or (as we have seen empirically) even a few base pairs outside the overlap. To position the exon boundaries, the overlap plus a few base pairs on each side is examined for splice donor sites, using functions that have different splice matrices depending on the organism chosen. The top few splice donor sites (by score) are then evaluated as to how much they affect the original alignment boundaries. The site that affects the boundaries the least is chosen, and is evaluated as to the presence of an acceptor site. The alignments are truncated or extended as necessary so that they terminate at the splice donor site and so that they do not overlap.</p> <h3>Final result</h3>
<p>The windows are examined carefully to get the percent identity per exon, the number of gaps per exon, the overall percent identity, the percent coverage of the mRNA, presence of an aligning or non-aligning poly(A) tail, number of splice donor sites and the presence or absence of splice donor and acceptor sites for each exon, and the occurrence of an mRNA that has a 5' or 3' end (or both) that does not align to the genomic sequence. If the overall percent identity and percent length coverage are above the user-defined cutoffs, a summary report is printed, and, if requested, a text alignment showing identities and mismatches is also printed.</p> <h3>Interspecies alignments</h3>
<p><b>spidey</b> is capable of performing interspecies alignments. The major difference in interspecies alignments is that the mRNA-genomic identity will not be close to 100% as it is in intraspecies alignments; also, the alignments have numerous and lengthy gaps. If <b>spidey</b> is used in its normal mode to do interspecies alignments, it produces gene models with many, many short exons. When the interspecies flag is set, <b>spidey</b> uses different BLAST parameters to encourage longer and more gaps and to not penalize as heavily for mismatches. This way, the alignments for the exons are much longer and more closely approximate the actual gene structure.</p> <h3>Extracting CDS alignments</h3>
<p>When <b>spidey</b> is run in network-aware mode or when ASN.1 files are used for the mRNA records, it is capable of extracting a CDS alignment from an mRNA alignment and printing the CDS information also. Since the CDS alignment is just a subset of the mRNA alignment, it is relatively straightforward to truncate the exon alignments as necessary and to generate a CDS alignment. Furthermore, the untranslated regions are now defined, so the percent identity for the 5' and 3' untranslated regions is also calculated.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-F</b> <i>N</i></dt> 
<dd>Start of genomic interval desired (from; 0-based).</dd> 
<dt><b>-G</b></dt> 
<dd>Input file is a GI list.</dd> 
<dt><b>-L</b> <i>N</i></dt> 
<dd>The extra-large intron size to use (default = 220000).</dd> 
<dt><b>-M</b> <i>filename</i></dt> 
<dd>File with donor splice matrix.</dd> 
<dt><b>-N</b> <i>filename</i></dt> 
<dd>File with acceptor splice matrix.</dd> 
<dt><b>-R</b> <i>filename</i></dt> 
<dd>File (including path) to repeat blast database for filtering.</dd> 
<dt><b>-S</b> <i>p/m</i></dt> 
<dd>Restrict to plus (p) or minus (m) strand of genomic sequence.</dd> 
<dt><b>-T</b> <i>N</i></dt> 
<dd>Stop of genomic interval desired (to; 0-based).</dd> 
<dt><b>-X</b></dt> 
<dd>Use extra-large intron sizes (increases the limit for initial and terminal introns from 100kb to 240kb and for all others from 35kb to 120kb); may result in significantly longer compute times.</dd> 
<dt><b>-a</b> <i>filename</i></dt> 
<dd>Output file for alignments when directed to a separate file with <b>-p 3</b> (default = spidey.aln).</dd> 
<dt><b>-c</b> <i>N</i></dt> 
<dd>Identity cutoff, in percent, for quality control purposes.</dd> 
<dt><b>-d</b></dt> 
<dd>Also try to align coding sequences corresponding to the given mRNA records (may require network access).</dd> 
<dt><b>-e</b> <i>X</i></dt> 
<dd>First-pass e-value (default = 1.0e-10). Higher values increase speed at the cost of sensitivity.</dd> 
<dt><b>-f</b> <i>X</i></dt> 
<dd>Second-pass e-value (default = 0.001).</dd> 
<dt><b>-g</b> <i>X</i></dt> 
<dd>Third-pass e-value (default = 10).</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input file containing the genomic sequence in ASN.1 or FASTA format. If your computer is running on a network that can access GenBank, you can substitute the desired accession number for the filename.</dd> 
<dt><b>-j</b></dt> 
<dd>Print ASN.1 alignment?</dd> 
<dt><b>-k</b> <i>filename</i></dt> 
<dd>File for ASN.1 output with <b>-k</b> (default = spidey.asn).</dd> 
<dt><b>-l</b> <i>N</i></dt> 
<dd>Length coverage cutoff, in percent.</dd> 
<dt><b>-m</b> <i>filename</i></dt> 
<dd>Input file containing the mRNA sequence(s) in ASN.1 or FASTA format, or a list of their accessions (with <b>-G</b>). If your computer is running on a network that can access GenBank, you can substitute a single accession number for the filename.</dd> 
<dt><b>-n</b> <i>N</i></dt> 
<dd>Number of gene models to return per input mRNA (default = 1).</dd> 
<dt><b>-o</b> <i>str</i></dt> 
<dd>Main output file (default = stdout; contents controlled by <b>-p</b>).</dd> 
<dt><b>-p</b> <i>N</i></dt> 
<dd>Print alignment?</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>summary and alignments together (default)</dd> 
<dt><b>1</b></dt> 
<dd>just the summary</dd> 
<dt><b>2</b></dt> 
<dd>just the alignments</dd> 
<dt><b>3</b></dt> 
<dd>summary and alignments in different files</dd>
</dl> <dl> 
<dt><b>-r</b> <i>c/d/m/p/v</i></dt> 
<dd>Organism of genomic sequence, used to determine splice matrices.</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>C. elegans</dd> 
<dt><b>d</b></dt> 
<dd>Drosophila</dd> 
<dt><b>m</b></dt> 
<dd>Dictyostelium discoideum</dd> 
<dt><b>p</b></dt> 
<dd>plant</dd> 
<dt><b>v</b></dt> 
<dd>vertebrate (default)</dd>
</dl> <dl> 
<dt><b>-s</b></dt> 
<dd>Tune for interspecies alignments.</dd> 
<dt><b>-t</b> <i>filename</i></dt> 
<dd>File with feature table, in 4 tab-delimited columns:</dd>
</dl> <dl> 
<dt><i>seqid</i></dt> 
<dd>(e.g., <b>NM_04377.1</b>)</dd> 
<dt><i>name</i></dt> 
<dd>(only <b>repetitive_region</b> is currently supported)</dd> 
<dt><i>start</i></dt> 
<dd>(0-based)</dd> 
<dt><i>stop</i></dt> 
<dd>(0-based)</dd>
</dl> <dl> 
<dt><b>-u</b></dt> 
<dd>Make a multiple alignment of all input mRNAs (which must overlap on the genomic sequence).</dd> 
<dt><b>-w</b></dt> 
<dd>Consider lowercase characters in input FASTA sequences to be masked.</dd>
</dl> <h2>AUTHOR</h2>
<p>Sarah Wheelan and others at the National Center for Biotechnology Information; Steffen Moeller contributed to this documentation.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.ncbi.nlm.nih.gov/spidey&gt;</p>
