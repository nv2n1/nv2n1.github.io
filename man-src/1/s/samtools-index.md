---
title: "samtools-index(1)"
name: "samtools-index"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-index/"
description: "samtools-index – indexes SAM/BAM/CRAM files"
---

<p>samtools-index – indexes SAM/BAM/CRAM files</p> <h2>SYNOPSIS</h2>
<p>samtools index -M [-bc] [-m INT] FILE FILE [FILE...]</p><p>samtools index [-bc] [-m INT] aln.sam|aln.bam|aln.cram [out.index]</p><h2>DESCRIPTION</h2>
<p>Index coordinate-sorted BGZIP-compressed SAM, BAM or CRAM files for fast random access. Note for SAM this only works if the file has been BGZF compressed first. (The first synopsis with multiple input <i>FILE</i>s is only available with Samtools 1.16 or later.)</p>
<p>This index is needed when <i>region</i> arguments are used to limit <b>samtools view</b> and similar commands to particular regions of interest.</p>
<p>When only one alignment file is being indexed, the output index filename can be specified via <b>-o</b> or as shown in the second synopsis.</p>
<p>When no output filename is specified, for a CRAM file <i>aln.cram</i>, index file <i>aln.cram</i><b>.crai</b> will be created; for a BAM file <i>aln.bam</i>, either <i>aln.bam</i><b>.bai</b> or <i>aln.bam</i><b>.csi</b> will be created; and for a compressed SAM file <i>aln.sam.gz</i>, either <i>aln.sam.gz</i><b>.bai</b> or <i>aln.sam.gz</i><b>.csi</b> will be created, depending on the index format selected.</p>
<p>The BAI index format can handle individual chromosomes up to 512 Mbp (2^29 bases) in length. If your input file might contain reads mapped to positions greater than that, you will need to use a CSI index.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --bai</b></dt> 
<dd>Create a BAI index. This is currently the default when no format options are used.</dd> 
<dt><b>-c, --csi</b></dt> 
<dd>Create a CSI index. By default, the minimum interval size for the index is 2^14, which is the same as the fixed value used by the BAI format.</dd> 
<dt><b>-m, --min-shift </b><i>INT</i></dt> 
<dd>Create a CSI index, with a minimum interval size of 2^INT.</dd> 
<dt><b>-M</b></dt> 
<dd>Interpret all filename arguments as alignment files to be indexed individually. (Without <b>-M</b>, filename arguments are interpreted solely as per the second synopsis.)</dd> 
<dt><b>-o, --output </b><i>FILE</i></dt> 
<dd>Write the output index to <i>FILE</i>. (Currently may only be used when exactly one alignment file is being indexed.)</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-idxstats</i>(1), <i>samtools-view</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
