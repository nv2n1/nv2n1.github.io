---
title: "insegt(1)"
name: "insegt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-insegt/"
description: "insegt – INtersecting SEcond Generation sequencing daTa with annotation"
---

<p>insegt – INtersecting SEcond Generation sequencing daTa with annotation</p> <h2>SYNOPSIS</h2>
<pre><code>insegt [OPTIONS] &lt;ALIGMENTS-FILE&gt; &lt;ANNOTATIONS-FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p>INSEGT is a tool to analyze alignments of RNA-Seq reads (single-end or paired-end) by using gene-annotations.</p>
<p>Input to INSEGT is a SAM file containing the alignments and a file containing the annotations of the reference genome, either in GFF or GTF format.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>ARGUMENT 0</b> <i>INPUT_FILE</i></dt> 
<dd>Valid filetype is: <i>.sam</i>.</dd> 
<dt><b>ARGUMENT 1</b> <i>INPUT_FILE</i></dt> 
<dd>Valid filetypes are: <i>.gtf</i> and <i>.gff</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Options: :</h3>
<dl> 
<dt><b>-ro</b>, <b>--read-output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output filename for read-output, which contains the mapped annotations followed by their parent annotation. Valid filetype is: <i>.gff</i>.</dd> 
<dt><b>-ao</b>, <b>--anno-output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output filename for anno-output, which contains the annotations similar to the GFF input and additionally the counts of the mapped reads and the normalized expression levels in RPKM. Valid filetype is: <i>.gff</i>.</dd> 
<dt><b>-to</b>, <b>--tuple-output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output filename for tuple-output, which contains exon tuples connected by reads or matepairs. Valid filetype is: <i>.gff</i>.</dd> 
<dt><b>-fo</b>, <b>--fusion-output</b> <i>STRING</i></dt> 
<dd>Output filename for fusion-output, which contains exon tuple of gene fusions (Advanced option, currently no output port for KNIME). One of <i>gff</i>.</dd> 
<dt><b>-n</b>, <b>--ntuple</b> <i>INTEGER</i></dt> 
<dd>ntuple Default: <i>2</i>.</dd> 
<dt><b>-o</b>, <b>--offset-interval</b> <i>INTEGER</i></dt> 
<dd>Offset to short alignment-intervals for search. Default: <i>5</i>.</dd> 
<dt><b>-t</b>, <b>--threshold-gaps</b> <i>INTEGER</i></dt> 
<dd>Threshold for allowed gaps in alignment (not introns). Default: <i>5</i>.</dd> 
<dt><b>-c</b>, <b>--threshold-count</b> <i>INTEGER</i></dt> 
<dd>Threshold for min. count of tuple for output. Default: <i>1</i>.</dd> 
<dt><b>-r</b>, <b>--threshold-rpkm</b> <i>DOUBLE</i></dt> 
<dd>Threshold for min. RPKM of tuple for output. Default: <i>0.0</i>.</dd> 
<dt><b>-m</b>, <b>--max-tuple</b></dt> 
<dd>Create only maxTuple (which are spanned by the whole read).</dd> 
<dt><b>-e</b>, <b>--exact-ntuple</b></dt> 
<dd>Create only Tuple of exact length n. By default all tuple up to the given length are computed (if -m is set, -e will be ignored).</dd> 
<dt><b>-u</b>, <b>--unknown-orientation</b></dt> 
<dd>Orientation of reads is unknown.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>insegt</b> <b>example/alignments.sam</b> <b>example/annotations.gff</b></dt> 
<dd>Run INSEGT on example files with default parameters.</dd> 
<dt><b>insegt</b> <b>-m</b> <b>example/alignments.sam</b> <b>example/annotations.gff</b></dt> 
<dd>Run INSEGT on example files and only compute maxTuple.</dd> 
<dt><b>insegt</b> <b>-c</b> <b>2</b> <b>example/alignments.sam</b> <b>example/annotations.gff</b></dt> 
<dd>Run INSEGT on example files and only output tuple with a min. count of 2.</dd>
</dl>
