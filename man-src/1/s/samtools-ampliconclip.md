---
title: "samtools-ampliconclip(1)"
name: "samtools-ampliconclip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-ampliconclip/"
description: "samtools-ampliconclip – clip reads using a BED file"
---

<p>samtools-ampliconclip – clip reads using a BED file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools ampliconclip [-o out.file] [-f stat.file] [--soft-clip] [--hard-clip] [--both-ends] [--strand] [--clipped] [--fail] [--filter-len INT] [--fail-len INT] [--unmap-len INT] [--no-excluded] [--rejects-file rejects.file] [--original] [--keep-tag] [--tolerance] [--no-PG] [-u] -b bed.file in.file</code></pre><h2>DESCRIPTION</h2>
<p>Clips the ends of read alignments if they intersect with regions defined in a BED file. While this tool was originally written for clipping read alignment positions which correspond to amplicon primer locations it can also be used in other contexts.</p>
<p>BED file entries used are chrom, chromStart, chromEnd and, optionally, strand. Standard BED file format must be used, so if strand is needed then the name and score fields must also be present (even though ampliconclip does not read them). There is a default tolerance of 5 bases when matching chromStart and chromEnd to alignments.</p>
<p>By default the reads are soft clipped and clip is only done from the 5' end.</p>
<p>Some things to be aware of. While ordering is not significant, adjustments to the left most mapping position (<i>POS</i>) will mean that coordinate sorted files will need resorting. In such cases the sorting order in the header is set to unknown. Clipping of reads results in template length (<i>TLEN</i>) being incorrect. This can be corrected by <b>samtools fixmates</b>. Any <i>MD</i> and <i>NM</i> aux tags will also be incorrect, which can be fixed by <b>samtools</b> <b>calmd</b>. By default <i>MD</i> and <i>NM</i> tags are removed though if the output is in CRAM format these tags will be automatically regenerated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b </b><i>FILE</i></dt> 
<dd>BED file of regions (e.g. amplicon primers) to be removed.</dd> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Output file name (defaults to stdout).</dd> 
<dt><b>-f </b><i>FILE</i></dt> 
<dd>File to write stats to (defaults to stderr).</dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed SAM, BAM or CRAM.</dd> 
<dt><b>--soft-clip</b></dt> 
<dd>Soft clip reads (default).</dd> 
<dt><b>--hard-clip</b></dt> 
<dd>Hard clip reads.</dd> 
<dt><b>--both-ends</b></dt> 
<dd>Clip at both the 5' and the 3' ends where regions match. When using this option the <b>--strand</b> option is ignored.</dd> 
<dt><b>--strand</b></dt> 
<dd>Use strand entry from the BED file to clip on the matching forward or reverse alignment.</dd> 
<dt><b>--clipped</b></dt> 
<dd>Only output clipped reads. Filter all others.</dd> 
<dt><b>--fail</b></dt> 
<dd>Mark unclipped reads as QC fail.</dd> 
<dt><b>--filter-len </b><i>INT</i></dt> 
<dd>Filter out reads of INT size or shorter. In this case soft clips are not counted toward read length. An INT of 0 will filter out reads with no matching bases.</dd> 
<dt><b>--fail-len </b><i>INT</i></dt> 
<dd>As <b>--filter-len</b> but mark as QC fail rather then filter out.</dd> 
<dt><b>--unmap-len </b><i>INT</i></dt> 
<dd>As <b>--filter-len</b> but mark as unmapped. Default is 0 (no matching reads). -1 will disable.</dd> 
<dt><b>--no-excluded</b></dt> 
<dd>Filter out any reads that are marked as QCFAIL or are unmapped. This works on the state of the reads before clipping takes place.</dd> 
<dt><b>--rejects-file </b><i>FILE</i></dt> 
<dd>Write any filtered reads out to a file.</dd> 
<dt><b>--primer-counts </b><i>FILE</i></dt> 
<dd>File to write with read counts per bed entry (bedgraph format).</dd> 
<dt><b>--original</b></dt> 
<dd>Add an OA tag with the original data for clipped files.</dd> 
<dt><b>--keep-tag</b></dt> 
<dd>In clipped reads, keep the possibly invalid NM and MD tags. By default these tags are deleted.</dd> 
<dt><b>--tolerance </b><i>INT</i></dt> 
<dd>The amount of latitude given in matching regions to alignments. Default 5 bases.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not at a PG line to the header.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Whitwham and Rob Davies, both from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-sort</i>(1), <i>samtools-fixmate</i>(1), <i>samtools-calmd</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
