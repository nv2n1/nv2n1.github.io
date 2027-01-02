---
title: "convert2bed(1)"
name: "convert2bed"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convert2bed/"
description: "convert2bed – manual page for convert2bed 2.4.42+dfsg"
---

<p>convert2bed – manual page for convert2bed 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>convert2bed</p>
<dl> 
<dt>version:</dt> 
<dd>2.4.42</dd> 
<dt>author:</dt> 
<dd>Alex Reynolds</dd>
<dd>Usage:</dd> 
 
<dd>$ convert2bed --input=fmt [--output=fmt] [options] &lt; input &gt; output</dd> 
 
<dd>Convert BAM, GFF, GTF, GVF, PSL, RepeatMasker (OUT), SAM, VCF and WIG genomic formats to BED or BEDOPS Starch (compressed BED)</dd> 
 
<dd>Input can be a regular file or standard input piped in using the hyphen character ('-'):</dd> 
 
<dd>$ some_upstream_process ... | convert2bed --input=fmt - &gt; output</dd> 
 
<dd>Input (required):</dd></dl>
<p><b>--input</b>=<i>[bam</i>|gff|gtf|gvf|psl|rmsk|sam|vcf|wig] (<b>-i</b> &lt;fmt&gt;)</p>
<dl> 
 
<dd>Genomic format of input file (required)</dd> 
 
<dd>Output:</dd>
</dl>
<p><b>--output</b>=<i>[bed</i>|starch] (<b>-o</b> &lt;fmt&gt;)</p>
<dl> 
 
<dd>Format of output file, either BED or BEDOPS Starch (optional, default is BED)</dd> 
 
<dd>Other processing options:</dd>
</dl>
<p><b>--do-not-sort</b> (<b>-d</b>)</p>
<dl> 
 
<dd>Do not sort BED output with sort-bed (not compatible with <b>--output</b>=<i>starch</i>)</dd>
</dl>
<p><b>--max-mem=</b>&lt;value&gt; (<b>-m</b> &lt;val&gt;)</p>
<dl> 
 
<dd>Sets aside &lt;value&gt; memory for sorting BED output. For example, &lt;value&gt; can be 8G, 8000M or 8000000000 to specify 8 GB of memory (default is 2G)</dd>
</dl>
<p><b>--sort-tmpdir=</b>&lt;dir&gt; (<b>-r</b> &lt;dir&gt;)</p>
<dl> 
 
<dd>Optionally sets [dir] as temporary directory for sort data, when used in conjunction with <b>--max-mem</b>=<i>[value]</i>, instead of the host's operating system default temporary directory</dd>
</dl>
<p><b>--starch-bzip2</b> (<b>-z</b>)</p>
<dl> 
 
<dd>Used with <b>--output</b>=<i>starch</i>, the compressed output explicitly applies the bzip2 algorithm to compress intermediate data (default is bzip2)</dd>
</dl>
<p><b>--starch-gzip</b> (<b>-g</b>)</p>
<dl> 
 
<dd>Used with <b>--output</b>=<i>starch</i>, the compressed output applies gzip compression on intermediate data</dd>
</dl>
<p><b>--starch-note=</b>&quot;xyz...&quot; (<b>-e</b> &quot;xyz...&quot;)</p>
<dl> 
 
<dd>Used with <b>--output</b>=<i>starch</i>, this adds a note to the Starch archive metadata</dd>
</dl>
<p><b>--help</b> | <b>--help[-bam</b>|-gff|-gtf|-gvf|-psl|-rmsk|-sam|-vcf|-wig] (<b>-h</b> | <b>-h</b> &lt;fmt&gt;)</p>
<dl> 
 
<dd>Show general help message (or detailed help for a specified input format)</dd>
</dl>
<p><b>--version</b> (<b>-w</b>)</p>
<dl> 
 
<dd>Show application version</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>convert2bed</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>convert2bed</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info convert2bed</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
