---
title: "samtools-import(1)"
name: "samtools-import"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-import/"
description: "samtools-import – converts FASTQ files to unmapped SAM/BAM/CRAM"
---

<p>samtools-import – converts FASTQ files to unmapped SAM/BAM/CRAM</p> <h2>SYNOPSIS</h2>
<pre><code>samtools import [options] [ fastq_file ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Reads one or more FASTQ files and converts them to unmapped SAM, BAM or CRAM. The input files may be automatically decompressed if they have a .gz extension.</p>
<p>The simplest usage in the absence of any other command line options is to provide one or two input files.</p>
<p>If a single file is given, it will be interpreted as a single-ended sequencing format unless the read names end with /1 and /2 in which case they will be labelled as PAIRED with READ1 or READ2 BAM flags set. If a pair of filenames are given they will be read from alternately to produce an interleaved output file, also setting PAIRED and READ1 / READ2 flags.</p>
<p>The filenames may be explicitly labelled using <b>-1</b> and <b>-2</b> for READ1 and READ2 data files, <b>-s</b> for an interleaved paired file (or one half of a paired-end run), <b>-0</b> for unpaired data and explicit index files specified with <b>--i1</b> and <b>--i2</b>. These correspond to typical output produced by Illumina bcl2fastq and match the output from <b>samtools fastq</b>. The index files will set both the <b>BC</b> barcode code and it's associated <b>QT</b> quality tag.</p>
<p>The Illumina CASAVA identifiers may also be processed when the <b>-i</b> option is given. This tag will be processed for READ1 / READ2, whether or not the read failed processing (QCFAIL flag), and the barcode sequence which will be added to the <b>BC</b> tag. This can be an alternative to explicitly specifying the index files, although note that doing so will not fill out the barcode quality tag.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s </b><i>FILE</i></dt> 
<dd>Import paired interleaved data from <i>FILE</i>.  </dd> 
<dt><b>-0 </b><i>FILE</i></dt> 
<dd>Import single-ended (unpaired) data from <i>FILE</i>. <p>Operationally there is no difference between the <b>-s</b> and <b>-0</b> options as given an interleaved file with /1 and /2 read name endings both will correctly set the PAIRED, READ1 and READ2 flags, and given data with no suffixes and no CASAVA identifiers being processed both will leave the data as unpaired. However their inclusion here is for more descriptive command lines and to improve the header comment describing the samtools fastq decode command.</p>  </dd> 
<dt><b>-1 </b><i>FILE</i><b>, -2 </b><i>FILE</i></dt> 
<dd>Import paired data from a pair of FILEs. The BAM flag PAIRED will be set, but not PROPER_PAIR as it has not been aligned. READ1 and READ2 will be stored in their original, unmapped, orientation.  </dd> 
<dt><b>--i1 </b><i>FILE</i><b>, --i2 FILE</b></dt> 
<dd>Specifies index barcodes associated with the <b>-1</b> and <b>-2</b> files. These will be appended to READ1 and READ2 records in the barcode (BC) and quality (QT) tags.  </dd> 
<dt><b>-i</b></dt> 
<dd>Specifies that the Illumina CASAVA identifiers should be processed. This may set the READ1, READ2 and QCFAIL flags and add a barcode tag.  </dd> 
<dt><b>-N, --name2</b></dt> 
<dd>Assume the read names are encoded in the SRA and ENA formats where the first word is an automatically generated name with the second field being the original name. This option extracts that second field instead.  </dd> 
<dt><b>--barcode-tag TAG</b></dt> 
<dd>Changes the auxiliary tag used for barcode sequence. Defaults to BC.  </dd> 
<dt><b>--quality-tag TAG</b></dt> 
<dd>Changes the auxiliary tag used for barcode quality. Defaults to QT.  </dd> 
<dt><b>-o</b><i>FILE</i></dt> 
<dd>Output to <i>FILE</i>. By default output will be written to stdout.  </dd> 
<dt><b>--order </b><i>TAG</i></dt> 
<dd>When outputting a SAM record, also output an integer tag containing the Nth record number. This may be useful if the data is to be sorted or collated in some manner and we wish this to be reversible. In this case the tag may be used with <b>samtools sort -t TAG</b> to regenerate the original input order. <p>Note integer tags can only hold up to 2^32 record numbers (approximately 4 billion). Data sets with more records can switch to using a fixed-width string tag instead, with leading 0s to ensure sort works. To do this specify TAG:LENGTH. E.g. <b>--order rn:12</b> will be able to sort up to 1 trillion records.</p>  </dd> 
<dt><b>-r </b><i>RG_line</i><b>, --rg-line </b><i>RG_line</i></dt> 
<dd>A complete <b>@RG</b> header line may be specified, with or without the initial &quot;@RG&quot; component. If specified this will also use the ID field from <i>RG_line</i> in each SAM records RG auxiliary tag. <p>If specified multiple times this appends to the RG line, automatically adding tabs between invocations.</p>  </dd> 
<dt><b>-R </b><i>RG_ID</i><b>, --rg </b><i>RG_ID</i></dt> 
<dd>This is a shorter form of the option above, equivalent to <b>--rg-line ID:</b><i>RG_ID</i>. If both are specified then this option is ignored.  </dd> 
<dt><b>-u</b></dt> 
<dd>Output BAM or CRAM as uncompressed data.  </dd> 
<dt><b>-T </b><i>TAGLIST</i></dt> 
<dd>This looks for any SAM-format auxiliary tags in the comment field of a fastq read name. These must match the &lt;alpha-num&gt;&lt;alpha-num&gt;:&lt;type&gt;:&lt;data&gt; pattern as specified in the SAM specification. <i>TAGLIST</i> can be blank or <b>*</b> to indicate all tags should be copied to the output, otherwise it is a comma-separated list of tag types to include with all others being discarded.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Convert a single-ended fastq file to an unmapped CRAM. Both of these commands perform the same action.</p>

<pre>samtools import -0 in.fastq -o out.cram
samtools import in.fastq &gt; out.cram
</pre>
<p>Convert a pair of Illumina fastqs containing CASAVA identifiers to BAM, adding the barcode information to the BC auxiliary tag.</p>

<pre>samtools import -i -1 in_1.fastq -2 in_2.fastq -o out.bam
samtools import -i in_[12].fastq &gt; out.bam
</pre>
<p>Specify the read group. These commands are equivalent</p>

<pre>samtools import -r &quot;$(echo -e 'ID:xyz\tPL:ILLUMINA')&quot; in.fq
samtools import -r &quot;$(echo -e '@RG\tID:xyz\tPL:ILLUMINA')&quot; in.fq
samtools import -r ID:xyz -r PL:ILLUMINA in.fq
</pre>
<p>Create an unmapped BAM file from a set of 4 Illumina fastqs from bcf2fastq, consisting of two read and two index tags. The CASAVA identifier is used only for setting QC pass / failure status.</p>

<pre>samtools import -i -1 R1.fq -2 R2.fq --i1 I1.fq --i2 I2.fq -o out.bam
</pre>
<p>Convert a pair of CASAVA barcoded fastq files to unmapped CRAM with an incremental record counter, then sort this by minimiser in order to reduce file space. The reversal process is also shown using samtools sort and samtools fastq.</p>

<pre>samtools import -i in_1.fq in_2.fq --order ro -O bam,level=0 | \
    samtools sort -@4 -M -o out.srt.cram -
samtools sort -@4 -O bam -u -t ro out.srt.cram | \
    samtools fastq -1 out_1.fq -2 out_2.fq -i --index-format &quot;i*i*&quot;
</pre>
 <h2>AUTHOR</h2>
<p>Written by James Bonfield of the Wellcome Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-fastq</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
