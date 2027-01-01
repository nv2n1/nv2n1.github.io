---
title: "samtools-dict(1)"
name: "samtools-dict"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-dict/"
description: "samtools-dict – create a sequence dictionary file from a fasta file"
---

<p>samtools-dict – create a sequence dictionary file from a fasta file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools dict ref.fasta|ref.fasta.gz</code></pre><h2>DESCRIPTION</h2>
<p>Create a sequence dictionary file from a fasta file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --assembly</b><i> STR</i></dt> 
<dd>Specify the assembly for the AS tag.</dd> 
<dt><b>-A, --alias, --alternative-name</b></dt> 
<dd>Add an AN tag with the same value as the SN tag, except that a “chr” prefix is removed if SN has one or added if it does not. For mitochondria (i.e., when SN is “M” or “MT”, with or without a “chr” prefix), also adds the remaining combinations of “chr/M/MT” to the AN tag.</dd> 
<dt><b>-H, --no-header</b></dt> 
<dd>Do not print the @HD header line.</dd> 
<dt><b>-l, --alt </b><i>FILE</i></dt> 
<dd>Add an AH tag to each sequence listed in the specified <i><a href="/docs/linux/man/1-bwa/">bwa</a></i>(1)-style <b>.alt</b> file. These files use SAM records to represent alternate locus sequences (as named in the <b>QNAME</b> field) and their mappings to the primary assembly.</dd> 
<dt><b>-o, --output</b><i> FILE</i></dt> 
<dd>Output to <i>FILE</i> [stdout].</dd> 
<dt><b>-s, --species</b><i> STR</i></dt> 
<dd>Specify the species for the SP tag.</dd> 
<dt><b>-u, --uri</b><i> STR</i></dt> 
<dd>Specify the URI for the UR tag. Defaults to the absolute path of <i>ref.fasta</i> unless reading from stdin.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Shane McCarthy from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i><a href="/docs/linux/man/1-bcftools/">bcftools</a></i>(1), <i><a href="/docs/linux/man/1-bwa/">bwa</a></i>(1), <i><a href="/docs/linux/man/5-sam/">sam</a></i>(5), <i><a href="/docs/linux/man/1-tabix/">tabix</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt; <br/> File format specification of SAM/BAM,CRAM,VCF/BCF: &lt;http://samtools.github.io/hts-specs&gt; <br/> Samtools latest source: &lt;https://github.com/samtools/samtools&gt; <br/> HTSlib latest source: &lt;https://github.com/samtools/htslib&gt; <br/> Bcftools website: &lt;http://samtools.github.io/bcftools&gt;</p>
