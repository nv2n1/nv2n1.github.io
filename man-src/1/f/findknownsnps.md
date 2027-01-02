---
title: "findknownsnps(1)"
name: "findknownsnps"
section: "1"
letter: "f"
url: "/docs/linux/man/1-findknownsnps/"
description: "findknownsnps – main executable for snpomatic"
---

<p>findknownsnps – main executable for snpomatic</p> <h2>SYNOPSIS</h2>
<pre><code>findknownsnps &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>findknownsnps is the main executable for the <b>snpomatic</b> software.</p> <h2>OPTIONS</h2>
<p>These options control whether output is written to file(s), standard output, or directly to a man pager.</p>
<p><b>--genome=GENOME_FILE</b></p>
<p>FASTA file with chromosomes (mandatory)</p>
<p><b>--fasta=FASTA_FILE</b></p>
<p>FASTA file with Solexa reads (mandatory, except when --fastq or --index is used)</p>
<p><b>--fasta=FASTA_FILE</b></p>
<p>FASTA file with Solexa reads (mandatory, except when --fastq or --index is used)</p>
<p><b>--fastq=FASTQ_FILE</b></p>
<p>FASTQ file with Solexa reads (mandatory, except when --fasta or --index is used)</p>
<p><b>--fastq2=FASTQ_FILE2</b></p>
<p>FASTQ file with Solexa reads (optional; read mate)</p>
<p><b>--nono=FILENAME</b></p>
<p>File with list of read names (!) to ignore (optional)</p>
<p><b>--regions=REGION_FILE</b></p>
<p>Region file for finding new SNPs (optional) [DEPRECATED]</p>
<p><b>--snps=SNP_FILE</b></p>
<p>Simple SNP file (optional)</p>
<p><b>--gff=GFF_FILE</b></p>
<p>GFF file with SNPs (optional)</p>
<p><b>--uniqueness=FILE</b></p>
<p>Output a uniqueness data file for the reference; no Solexa reads needed; implies—noshortcuts` (optional)</p>
<p><b>--pileup=FILE</b></p>
<p>Outputs complete pileup into that file (optional)</p>
<p><b>--cigar=FILE</b></p>
<p>Outputs alignment in CIGAR format (optional)</p>
<p><b>--gffout=FILE</b></p>
<p>Outputs reads in GFF format (optional)</p>
<p><b>--coverage=FILENAME</b></p>
<p>Outputs (high depth) coverage data (optional)</p>
<p><b>--wobble=FILENAME</b></p>
<p>Outputs a list of possible variations (optional; paired reads only) [UNDER CONSTRUCTION]</p>
<p><b>--fragmentplot=FILENAME</b></p>
<p>Outputs a plot of fragment size distribution to a file (optional)</p>
<p><b>--snpsinreads=FILENAME</b></p>
<p>Outputs a list of reads containing known SNPs to a file (optional)</p>
<p><b>--indelplot=FILENAME</b></p>
<p>Outputs indel data to a file (optional)</p>
<p><b>--inversions=FILENAME</b></p>
<p>For paired reads, writes read matches indicating inversions into a file (optional)</p>
<p><b>--faceaway=FILENAME</b></p>
<p>For paired reads, writes read matches that &quot;face away&quot; from each other into a file (optional)</p>
<p><b>--sqlite=FILENAME</b></p>
<p>Creates a sqlite text file with alignment data [EXPERIMENTAL] (optional)</p>
<p><b>--sam=FILENAME</b></p>
<p>Creates a SAM alignment file (optional)</p>
<p><b>--spancontigs=FILENAME</b></p>
<p>Outputs read pairs where &quot;half&quot; reads map uniquely to different contigs (optional)</p>
<p><b>--bins=FILE_PREFIX</b></p>
<p>Outputs no-match, single-match and multi-match Solexa reads into prefixed files (optional)</p>
<p><b>--binmask=MASK</b></p>
<p>Mask of 1s and 0s to turn off individual bins. Order: No match, single match, multi-match, IUPAC. Example: 0100 creates only single-match bin. (optional; default:1111)</p>
<p><b>--pair=NUMBER</b></p>
<p>For paired reads, the length of the first part of the read (mandatory for paired reads)</p>
<p><b>--fragment=NUMBER</b></p>
<p>For paired reads, the average fragment length (mandatory for paired reads)</p>
<p><b>--variance=NUMBER</b></p>
<p>For paired reads, the variance of the fragment length to either side (optional; default: 1/4 of fragment size)</p>
<p><b>--wobblemax=NUMBER</b></p>
<p>Maximum number of mismatches for wobble (optional; default 2; see --wobble)</p>
<p><b>--mspi=NUMBER</b></p>
<p>Maximum number of SNPs per chromosomal index (optional; default:8)</p>
<p><b>--index=FILENAME</b></p>
<p>Index filename (index will be created if it does not exist; optional)</p>
<p><b>--noshortcuts</b></p>
<p>Will process all chrososomal regions, even those with lots’o’repeats (optional; no value)</p>
<p><b>--snpsonly</b></p>
<p>Only lists found SNPs in the pileup (optional; no value)</p>
<p><b>--chromosome=NAME</b></p>
<p>Discards all chromosomes but NAME prior to run (optional)</p>
<p><b>--index_from=NUMBER</b></p>
<p>Starts indexing at this position on all chromosomes (optional)</p>
<p><b>--index_to=NUMBER</b></p>
<p>Stops indexing at this position on all chromosomes (optional)</p>
<p><b>--chop=NUMBER</b></p>
<p><br/> For paired reads, if one but not the other matches, shorten the other by NUMBER` bases (optional)</p>
<p><b>--index1=NUMBER`</b></p>
<p>Length of internal index 1 (optional; default:10)</p>
<p><b>--index2=NUMBER</b></p>
<p>Length of internal index 2 (optional; default:16)</p>
<p><b>--memory_save=NUMBER</b></p>
<p>Indexes the genome every NUMBER of positions; saves memory and runtime, but can have strange side effects (optional)</p>
<p><b>--multimatch</b></p>
<p>Puts a multiple-matching read to a random position (optional) [currently paired reads only]</p>
<p><b>--singlematch</b></p>
<p>Only performs additional output functions for single matches (optional) [currently paired reads only]</p>
<p><b>--foum</b></p>
<p>For paired reads, at least one read has to match uniquely in the genome (force one unique match) (optional)</p>
<p><b>--mismatch</b></p>
<p>The number of mismatches allowed outside the index (index1+index2) (optional)</p>
<p><b>--rpa=FILENAME</b></p>
<p>Writes all read pair alignments into a file (optional)</p>
