---
title: "samtools-reference(1)"
name: "samtools-reference"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-reference/"
description: "samtools-reference – extracts an embedded reference from a CRAM file"
---

<p>samtools-reference – extracts an embedded reference from a CRAM file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools reference [-q] [-r region] [-o out.fa] in.cram</code></pre><h2>DESCRIPTION</h2>
<p>Creates the reference from aligned data using either the MD:Z auxiliary tags or an embedded reference in a CRAM file. The output is a FASTA file.</p>
<p>For the embedded reference mode (<b>-e</b>) this operation is fast, but only works on CRAMs produced using <b>--output-fmt-option embed_ref=1</b>. Note this may not be the complete reference used. Each CRAM slice will hold the entire reference that spans the slice coordinates, but gaps in coverage can lead to gaps between slices. However this reference should be suitable for passing into a CRAM decode (<b>samtools view -T ref.fa</b>).</p>
<p>For SAM/BAM files or CRAMs without reference, using the MD:Z tag may also produce an incomplete reference. Unlike embedded reference, this reference may not be sufficient for decoding a CRAM file as the CRAM slice headers store the MD5sum of the portion of reference than spans that slice, but the slice may not have 100% coverage leading to Ns in the computed reference. However it should still be possible to decode such CRAMs by ignoring the md5 mismatches using e.g. <b>samtools view</b> <b>--input-fmt-option ignore_md5=1</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>Enable CRAM embedded reference mode.  </dd> 
<dt><b>-q</b></dt> 
<dd>Enables quiet mode and will produce no output. By default a line per reference is reporting describing the percentage with non-N bases.  </dd> 
<dt><b>-r </b><i>region</i></dt> 
<dd>Specifies a single region to produce the reference from. If specified, an index file must be present.  </dd> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Write the FASTA records to <i>FILE</i>. By default this is sent to stdout.  </dd> 
<dt><b>-@ </b><i>INT</i></dt> 
<dd>The number of BAM/CRAM decompression threads to use in addition to the main thread [0]. <p>Note this does not multi-thread the main reference generation steps, so scaling may be capped by 2 or 3 threads, depending on the data. It will also not affect the <b>-e</b> option for CRAM embedded reference, although this is already the fastest method.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by James Bonfield from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
