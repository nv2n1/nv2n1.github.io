---
title: "sambamba-view(1)"
name: "sambamba-view"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-view/"
description: "sambamba-view – tool for extracting information from SAM/BAM files"
---

<p><b>sambamba-view</b> - tool for extracting information from SAM/BAM files</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba view OPTIONS &lt;input.bam | input.sam&gt; [region1 [...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>sambamba view</b> allows to efficiently filter SAM/BAM files for alignments satisfying various conditions, as well as access its SAM header and information about reference sequences. In order to make these data readily available for consumption by scripts in Perl/Python/Ruby, JSON output is provided.</p>
<p>By default, the tool expects BAM file as an input. In order to work with SAM, specify <b>-S</b>|<b>--sam-input</b> as a command-line option, the tool does NOT try to guess file format from the extension. Beware that when reading SAM, the tool will skip tags which don´t conform to the SAM/BAM specification, and set invalid fields to their default values.</p> <h2>FILTERING</h2>
<p>Filtering is presented in two ways. First, you can specify a condition with <b>-F</b> option, using a special language for filtering, described at</p>
<p>https://github.com/lomereiter/sambamba/wiki/%5Bsambamba-view%5D-Filter-expression-syntax</p>
<p>Second, if you have an indexed BAM file, several regions can be specified as well. The syntax for regions is the same as in samtools: <i>chr</i>:<i>beg</i>-<i>end</i> where <i>beg</i> and <i>end</i> are 1-based start and end of a closed-end interval on the reference <i>chr</i>.</p> <h2>JSON</h2>
<p>Alignment record JSON representation is a hash with keys ´qname´, ´flag´, ´rname´, ´pos´, ´mapq´, ´cigar´, ´rnext´, ´qual´, ´tags´, e.g.</p>
<p>{&quot;qname&quot;:&quot;EAS56_57:6:190:289:82&quot;,&quot;flag&quot;:69,&quot;rname&quot;:&quot;chr1&quot;,&quot;pos&quot;:100, <br/> &quot;mapq&quot;:0,&quot;cigar&quot;:&quot;*&quot;,&quot;rnext&quot;:&quot;=&quot;,&quot;pnext&quot;:100,&quot;tlen&quot;:0, <br/> &quot;seq&quot;:&quot;CTCAAGGTTGTTGCAAGGGGGTCTATGTGAACAAA&quot;, <br/> &quot;qual&quot;:[27,27,27,22,27,27,27,26,27,27,27,27,27,27,27,27,23,26,26,27, <br/> 22,26,19,27,26,27,26,26,26,26,26,24,19,27,26],&quot;tags&quot;:{&quot;MF&quot;:192}}</p>
<p>JSON representation mimics SAM format except quality is given as an array of integers.</p>
<p>Postprocessing JSON output is best accomplished with https://stedolan.github.io/jq/</p>
<p>The output is one line per read, for building a proper JSON array pipe the output into <b>jq --slurp</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--filter</b>=<i>FILTER</i></dt> 
<dd>Set custom filter for alignments.</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Specify output format. <i>FORMAT</i> must be one of sam, bam, or json (in lowercase). Default is SAM.</dd> 
<dt><b>-h</b>, <b>--with-header</b></dt> 
<dd>Print SAM header before reads. This is always done for BAM output.</dd> 
<dt><b>-H</b>, <b>--header</b></dt> 
<dd>Print only SAM header to STDOUT. If <i>FORMAT</i> is sam or bam, its text version is printed, otherwise JSON object is written.</dd> 
<dt><b>-I</b>, <b>--reference-info</b></dt> 
<dd>Output to STDOUT reference sequence names and lengths in JSON (see <i>EXAMPLES</i>).</dd> 
<dt><b>-L</b>, <b>--regions</b>=<i>BEDFILE</i></dt> 
<dd>Intersect a file with regions specified in the BED file.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Output to STDOUT only the number of matching records, -hHI options are ignored.</dd> 
<dt><b>-v</b>, <b>--valid</b></dt> 
<dd>Output only valid reads.</dd> 
<dt><b>-S</b>, <b>--sam-input</b></dt> 
<dd>Specify that the input is SAM file (default is BAM for all operations).</dd> 
<dt><b>-p</b>, <b>--show-progress</b></dt> 
<dd>Show progressbar in STDERR. Works only for BAM files, and with no regions specified, i.e. only when reading full file.</dd> 
<dt><b>-l</b>, <b>--compression-level</b>=<i>COMPRESSION_LEVEL</i></dt> 
<dd>Set compression level for BAM output, a number from 0 to 9.</dd> 
<dt><b>-o</b>, <b>--output-filename</b>=<i>FILENAME</i></dt> 
<dd>Specify output filename (by default everything is written to STDOUT).</dd> 
<dt><b>-t</b>, <b>--nthreads</b>=<i>NTHREADS</i></dt> 
<dd>Number of threads to use.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print basic reference sequence information:</p>
<dl> 
 
<dd> <pre> $ sambamba view --reference-info ex1_header.bam
 [{&quot;name&quot;:&quot;chr1&quot;,&quot;length&quot;:1575},{&quot;name&quot;:&quot;chr2&quot;,&quot;length&quot;:1584}]</pre> </dd> 
 

</dl>
<p>Count reads with mapping quality not less than 50:</p>
<dl> 
 
<dd> <pre> $ sambamba view -c -F &quot;mapping_quality &gt;= 50&quot; ex1_header.bam
 3124</pre> </dd> 
 

</dl>
<p>Count properly paired reads overlapping 100..200 on chr1:</p>
<dl> 
 
<dd> <pre> $ sambamba view -c -F &quot;proper_pair&quot; ex1_header.bam chr1:100-200
 39</pre> </dd> 
 

</dl>
<p>Output header in JSON format:</p>
<dl> 
 
<dd> <pre> $ sambamba view --header --format=json ex1_header.bam
 {&quot;format_version&quot;:&quot;1.3&quot;,&quot;rg_lines&quot;:[],
  &quot;sq_lines&quot;:[{&quot;sequence_length&quot;:1575,&quot;species&quot;:&quot;&quot;,&quot;uri&quot;:&quot;&quot;,
  &quot;sequence_name&quot;:&quot;chr1&quot;,&quot;assembly&quot;:&quot;&quot;,&quot;md5&quot;:&quot;&quot;},
  {&quot;sequence_length&quot;:1584,&quot;species&quot;:&quot;&quot;,&quot;uri&quot;:&quot;&quot;,
  &quot;sequence_name&quot;:&quot;chr2&quot;,&quot;assembly&quot;:&quot;&quot;,&quot;md5&quot;:&quot;&quot;}],
  &quot;sorting_order&quot;:&quot;coordinate&quot;,&quot;pg_lines&quot;:[]}</pre> </dd> 
 

</dl> <h2>SEE ALSO</h2>
<p>For more information on the original samtools VIEW behaviour, check out the samtools documentation <i>http://samtools.sourceforge.net/samtools.shtml</i>.</p>
