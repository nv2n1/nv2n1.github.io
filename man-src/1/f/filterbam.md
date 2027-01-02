---
title: "filterBam(1)"
name: "filterbam"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filterbam/"
description: "filterBam – filter BAM file for use with AUGUSTUS tools"
---

<p>filterBam – filter BAM file for use with AUGUSTUS tools</p> <h2>SYNOPSIS</h2>
<pre><code>filterBam --in in.bam --out out.bam [options]</code></pre><h2>DESCRIPTION</h2>
<p>The input file must be sorted lexicographically by 'queryname', with e.g.</p>

<p>•Convert the file into SAM format, sort lexicographically by queryname and convert back again into BAM format.
<br/>
E.g.
<br/>
<b>export LC_ALL=C</b>
<br/>
<b>samtools view -H file.bam &gt; file_sorted.sam</b>
<br/>
<b>samtools view file.bam | sort -k 1 &gt;&gt; file_sorted.sam</b>
<br/>
<b>samtools view -bS file_sorted.sam &gt; file_sorted.bam</b>
<br/>
[be aware: 'export LC_ALL=C' might be used because sort ignores characters like ':']
<br/>
Also, please bear in mind that this will require converting your BAM file into SAM.</p>

<p>•<b>samtools</b> and <b>bamtools</b> provide facilities to do the sorting, but they are not guaranteed to work because of the problem mentioned above.</p>

<p>•In the case of <b>samtools</b>, the command to sort by 'queryname' is:
<br/>
<b>samtools sort -n -o file_sorted.bam file.bam</b>
<br/>
For more information check the man page included in samtools distribution.</p>

<p>•bamtools can also sort bam files:
<br/>
<b>bamtools sort -byname -in file.bam -out file_sorted.bam</b>
<br/>
but only provides the option to do it by queryname.</p> <h2>OPTIONS</h2> <h3>Mandatory options</h3>
<p><b>-i</b>, <b>--in=in.bam</b></p>
<p>input file in BAM format</p>
<p><b>-o</b>, <b>--out=out.bam</b></p>
<p>output file in BAM format</p> <h3>Optional options</h3>
<p><b>-u</b>, <b>--uniq</b></p>
<p>keep only the best match, remove all matches, if the second best is not much worse</p>
<p><b>-q f</b>, <b>--uniqThresh=f</b></p>
<p>threshold % for uniq, second best must be lower than this fraction of best to keep the best match (default 0.96)</p>
<p><b>-b</b>, <b>--best</b></p>
<p>output all best matches that satisfy minId and minCover</p>
<p><b>-e n</b>, <b>--minId=n</b></p>
<p>minimal percentage of identity (default 92)</p>
<p><b>-c n</b>, <b>--minCover=n</b></p>
<p>minimal percentage of coverage of the query read (default 80)</p>
<p><b>-n</b>, <b>--noIntrons</b></p>
<p>do not allow longer gaps -for RNA-RNA alignments-</p>
<p><b>-l n</b>, <b>--insertLimit=n</b></p>
<p>maximum assumed size of inserts (default 10)</p>
<p><b>-s n</b>, <b>--maxSortesTest=n</b></p>
<p>test if input file is sorted by query name for this number of alignments (default 100000)</p>
<p><b>-p</b>, <b>--paired</b></p>
<p>require that paired reads are on opposite strands of same target. Requires alignment names to contain the suffixes /1,/2 or /f,/r.</p>
<p><b>-w</b>, <b>--pairwiseAlignments</b></p>
<p>use in case alignments were done in pairwise fashion</p>
<p><b>-x n</b>, <b>--maxIntronLen=n</b></p>
<p>maximal separation of paired reads (default 500000)</p>
<p><b>-d file</b>, <b>--pairBedFile=file</b></p>
<p>file name of pairedness coverage: a BED format file in which for each position the number of filtered read pairs is reported that contain the position in or between the reads</p>
<p><b>-g file</b>, <b>--commonGeneFile=file</b></p>
<p>file name in which to write cases where one read maps several different genes</p>
<p><b>-t n</b>, <b>--threads=n</b></p>
<p>use n threads for compression/decompression (default 1); available only if library SeqLib &gt;= 1.2 is used</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>output debugging info</p>
<p><b>-h</b>, <b>--help</b></p>
<p>produce help message.</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>
