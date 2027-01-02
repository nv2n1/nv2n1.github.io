---
title: "bam2hints(1)"
name: "bam2hints"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bam2hints/"
description: "bam2hints – convert mRNA-to-genome alignments in BAM format into a hint file for AUGUSTUS"
---

<p>bam2hints – convert mRNA-to-genome alignments in BAM format into a hint file for AUGUSTUS</p> <h2>SYNOPSIS</h2>
<pre><code>bam2hints [parameters] [--in=example.bam] [--out=hints.gff]</code></pre><h2>OPTIONS</h2>
<p>The input BAM file must be sorted by target (=genome) sequence names and within the sequences by begin coordinates.</p> <h3>Parameters:</h3>
<p><b>--in=example.bam</b></p>
<p>Input BAM file. This option can be omitted only on UNIX platforms. Then bam2hints reads from the standard input stream.</p>
<p><b>--out=hints.gff</b></p>
<p>Output hints gff file. If this option is omitted, then bam2hints will write to the standard output stream.</p>
<p><b>--priority=n</b>/<b>-p</b></p>
<p>priority of hint group (set to 4)</p>
<p><b>--maxgaplen=n</b>/<b>-g</b></p>
<p>gaps at most this length are simply closed (set to 14)</p>
<p><b>--minintronlen=n</b>/<b>-m</b></p>
<p>alignments with gaps shorter than this and longer than maxgaplen are discarded (set to 32)</p>
<p><b>--maxintronlen=n</b>/<b>-M</b></p>
<p>alignments with longer gaps are discarded (set to 350000)</p>
<p><b>--MinEndBlockLen=n</b>/<b>-b</b></p>
<p>minimum length of a 'dangling' exon (set to 8)</p>
<p><b>--maxQgaplen=n</b>/<b>-q</b></p>
<p>maximum length of gap in query (cDNA) sequence (set to 5)</p>
<p><b>--exonhints</b>/<b>-x</b></p>
<p>compute exonpart, exon and splice site hints in addition to intron hints (set to 0=Off). You should generate exonpart hints from RNA-Seq using wiggle (.wig) input to wig2hints.</p>
<p><b>--ep_cutoff=n</b>/<b>-e</b></p>
<p>this many bp are cut off of each exonpart hint at end of alignment (set to 10)</p>
<p><b>--source=s</b>/<b>-s</b></p>
<p>source identifier (set to 'E')</p>
<p><b>--intronsonly</b>/<b>-I</b></p>
<p>only retrieve intron hints (e.g. because the exon(part) hints are retrieved by converting to a wig track, set to 1=On). Deprecated as this is the default now.</p>
<p><b>--nomult</b>/<b>-n</b></p>
<p>do not summarize multiple identical intron hints to a single one (set to 0=Off)</p>
<p><b>--remove_redundant</b>/<b>-r</b></p>
<p>only keep the strongest hint for a region (set to 0=Off)</p>
<p><b>--maxcoverage=n</b>/<b>-C</b></p>
<p>maximal number of hints at a given position (0: filtering deactivated). A high value causes long running time of AUGUSTUS in regions with thousands of cDNA alignments. (set to 0)</p>
<p><b>--ssOn</b>/<b>-S</b></p>
<p>include splice site (dss, ass) hints in output (set to 0=Off)</p>
<p><b>--trunkSS</b>/<b>-T</b></p>
<p>include splice sites hints from the ends of a truncated alignment (contig too short, set to 0=Off)</p>
<p><b>--score=f</b>/<b>-s</b></p>
<p>fill this number in in the score column (set to 0)</p>
<p><b>--maxgenelen=n</b>/<b>-G</b></p>
<p>alignments of the same clone are considered to be of the same gene if not separated by more than this (set to 400000). Alignments that span more than this are ignored, but better filter long introns through an alignment program.</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>
