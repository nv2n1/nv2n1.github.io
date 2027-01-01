---
title: "samtools-reset(1)"
name: "samtools-reset"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-reset/"
description: "samtools-reset – removes the alignment information added by aligners and updates flags accordingly"
---

<p>samtools-reset – removes the alignment information added by aligners and updates flags accordingly</p> <h2>SYNOPSIS</h2>
<pre><code>samtools reset [-o FILE] [-x,--remove-tag STR] [--keep-tag STR] [--reject-PG pgid] [--no-RG] [--no-PG] [--dupflag] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes the alignment information added by the aligner. CIGAR and reference data are removed. Flags are updated as unmapped, non-duplicate and as not a proper pair. If the alignment was in reverse direction, data and its quality values are reversed and complemented and the reverse flag is reset. Supplementary and secondary alignment data are discarded.</p>
<p>Aux tags that will be retained in output can be controlled by keep-tag and remove-tag/x. These options take tags as comma separated lists. Aux tags AS, CC, CG, CP, H1, H2, HI, H0, IH, MC, MD, MQ, NM, SA and TS are removed by default, this can be overridden using keep-tag.</p>
<p>PG and RG tags from input are written on the output by default. CO lines are not retained after this operation.</p>
<p>The sort order is unchanged, so users may consider combining this with <b>samtools collate</b> or <b>sort -n</b> if it is a requirement to group pairs of sequences together.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Output file to which reset data is to be written. If not given, standard output will be used.  </dd> 
<dt><b>-x </b><i>STR</i><b>, --remove-tag </b><i>STR</i></dt> 
<dd>Read tag(s) to exclude from output (repeatable) [null]. This can be a single tag or a comma separated list. Alternatively the option itself can be repeated multiple times. <p>If the list starts with a `^' then it is negated and treated as a request to remove all tags except those in <i>STR</i>. The list may be empty, so <b>-x ^</b> will remove all tags.</p>  </dd> 
<dt><b>--keep-tag </b><i>STR</i></dt> 
<dd>This keeps <i>only</i> tags listed in <i>STR</i> and is directly equivalent to <b>--remove-tag ^</b><i>STR</i>. Specifying an empty list will remove all tags. If both <b>--keep-tag</b> and <b>--remove-tag</b> are specified then <b>--keep-tag</b> has precedence.  </dd> 
<dt><b>--reject-PG </b><i>pgid</i></dt> 
<dd>The PG line which has the ID matching <i>pgid</i> and all subsequent PG lines will be removed. If the option itself is absent, the default, all PG entries will be in output.  </dd> 
<dt><b>--no-RG</b></dt> 
<dd>RG lines in input will be discarded with this option. By default, RG lines will be present in output. <p>With this option, RG aux tags will also be discarded.</p>  </dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file listing the <b>reset</b> command. By default the PG entry for reset will be present in the output.  </dd> 
<dt><b>--dupflag</b></dt> 
<dd>Keep the duplicate flag as it is. This option is absent by default and alignments are marked non-duplicates.  </dd> 
<dt><b>-@, --threads </b><i>N</i></dt> 
<dd>This gives the number of worker threads to be used.  </dd> 
<dt><b>-O, --output-fmt </b><i>FMT[,options]</i></dt> 
<dd>Sets the format of the output file and any associated format-specific options. If this option is not present, the format is identified from the output file name extension.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Basic usage, to reset the data:</p>

<pre>samtools reset -o out.bam in.bam
</pre>
<p>To keep aux tags RG and BC in the output:</p>

<pre>samtools reset -o out.sam --keep-tag RG,BC in.bam
</pre>
<p>To discard PG entries from 'bwa_index' onwards,</p>

<pre>samtools reset -o out.sam --reject-PG=bwa_index
</pre>
<p>To set output format for use within a pipeline:</p>

<pre>samtools collate -O -u input.cram | \
  samtools reset --output-fmt BAM,level=0 | \
  myaligner -I bam -o out.bam
</pre>
 <h2>AUTHOR</h2>
<p>Written by Vasudeva Sarma of the Wellcome Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-collate</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
