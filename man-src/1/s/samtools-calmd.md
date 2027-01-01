---
title: "samtools-calmd(1)"
name: "samtools-calmd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-calmd/"
description: "samtools-calmd – calculates MD and NM tags"
---

<p>samtools-calmd – calculates MD and NM tags</p> <h2>SYNOPSIS</h2>
<pre><code>samtools calmd [-Eeubr] [-C capQcoef] aln.bam ref.fasta</code></pre><h2>DESCRIPTION</h2>
<p>Generate the MD tag. If the MD tag is already present, this command will give a warning if the MD tag generated is different from the existing tag. Output SAM by default.</p>
<p>Calmd can also read and write CRAM files although in most cases it is pointless as CRAM recalculates MD and NM tags on the fly. The one exception to this case is where both input and output CRAM files have been / are being created with the <i>no_ref</i> option.</p>
<p>Note that some aligners do not include sequence or confidence values in secondary and supplementary alignment records. Where this happens in SAM files, a “*” character will be seen in the <b>SEQ</b> and <b>QUAL</b> columns. These records will be skipped, as it is not possible to recalculate the MD and NM tags without access to the query sequence. <b>samtools calmd</b> will emit a warning if any records have been skipped for this reason.</p>
<p>Calmd works best on position-sorted input files, as with these it can stream through the reference sequence and so doesn't have to store much reference data at any one time. For other orderings, it may have to switch to a caching mode which keeps the reference sequences in memory. This will result in calmd using more memory (up to the full size of the reference) than it would in the position-sorted case. Note also that versions of samtools calmd up to 1.16.1 should only be used on position sorted inputs as they could be very slow when run on other orderings.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>When used jointly with <b>-r</b> this option overwrites the original base quality.</dd> 
<dt><b>-e</b></dt> 
<dd>Convert a the read base to = if it is identical to the aligned reference base. Indel caller does not support the = bases at the moment.</dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed BAM</dd> 
<dt><b>-b</b></dt> 
<dd>Output compressed BAM</dd> 
<dt><b>-C</b><i> INT</i></dt> 
<dd>Coefficient to cap mapping quality of poorly mapped reads. See the <b>mpileup</b> command for details. [0]</dd> 
<dt><b>-r</b></dt> 
<dd>Compute the BQ tag (without -A) or cap base quality by BAQ (with -A).</dd> 
<dt><b>-E</b></dt> 
<dd>Extended BAQ calculation. This option trades specificity for sensitivity, though the effect is minor.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>o</dt> 
<dd>Dump BAQ applied alignment for other SNP callers:  <pre>samtools calmd -bAr aln.bam &gt; aln.baq.bam
    </pre> <p>It adds and corrects the <b>NM</b> and <b>MD</b> tags at the same time. The <b>calmd</b> command also comes with the <b>-C</b> option, the same as the one in <b>mpileup</b>. Apply if it helps.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-mpileup</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
