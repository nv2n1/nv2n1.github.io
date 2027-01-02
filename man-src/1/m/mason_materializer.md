---
title: "mason_materializer(1)"
name: "mason_materializer"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mason_materializer/"
description: "mason_materializer – VCF Materialization"
---

<p>mason_materializer – VCF Materialization</p> <h2>SYNOPSIS</h2>
<pre><code>mason_materializer [OPTIONS] -ir IN.fa -iv IN.vcf -o OUT.fa</code></pre><h2>DESCRIPTION</h2>
<p>Apply variants from <i>IN.vcf</i> to <i>IN.fa</i> and write the results to <i>out.fa</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Low verbosity.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Higher verbosity.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Highest verbosity.</dd> 
<dt><b>--seed</b> <i>UINT64</i></dt> 
<dd>Seed for random number generation. Default: <i>0</i>.</dd> 
<dt><b>--meth-seed</b> <i>UINT64</i></dt> 
<dd>Seed for methylation simulation random number generation. Default: <i>0</i>.</dd> 
<dt><b>-o</b>, <b>--out</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output of materialized contigs. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>--out-breakpoints</b> <i>OUTPUT_FILE</i></dt> 
<dd>TSV file to write breakpoints in variants to. Valid filetypes are: <i>.txt</i> and <i>.tsv</i>.</dd> 
<dt><b>--haplotype-name-sep</b> <i>STRING</i></dt> 
<dd>String separating contig name from haplotype number. Default: <i>/</i>.</dd> 
<dt><b>--meth-fasta-in</b> <i>INPUT_FILE</i></dt> 
<dd>FASTA file with methylation levels of the input file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>--meth-fasta-out</b> <i>OUTPUT_FILE</i></dt> 
<dd>FASTA file with methylation levels of the output file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h3>Apply VCF Variants to Reference:</h3>
<dl> 
<dt><b>-ir</b>, <b>--input-reference</b> <i>INPUT_FILE</i></dt> 
<dd>Path to FASTA file to read the reference from. Many contigs in a reference might be a problem due to many file handles that need to be opened. Check the hard limit of file handles with 'ulimit -Hn' and increase the soft limit to the hard limit with 'ulimit -Sn &lt;number&gt;' if necessary. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-iv</b>, <b>--input-vcf</b> <i>INPUT_FILE</i></dt> 
<dd>Path to the VCF file with variants to apply. Valid filetype is: <i>.vcf[.*]</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h3>Methylation Level Simulation:</h3>
<dl> 
<dt><b>--methylation-levels</b></dt> 
<dd>Enable methylation level simulation.</dd> 
<dt><b>--meth-cg-mu</b> <i>DOUBLE</i></dt> 
<dd>Median of beta distribution for methylation level of CpG loci. In range [0..1]. Default: <i>0.6</i>.</dd> 
<dt><b>--meth-cg-sigma</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of beta distribution for methylation level of CpG loci. In range [0..1]. Default: <i>0.03</i>.</dd> 
<dt><b>--meth-chg-mu</b> <i>DOUBLE</i></dt> 
<dd>Median of beta distribution for methylation level of CHG loci. In range [0..1]. Default: <i>0.08</i>.</dd> 
<dt><b>--meth-chg-sigma</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of beta distribution for methylation level of CHG loci. In range [0..1]. Default: <i>0.008</i>.</dd> 
<dt><b>--meth-chh-mu</b> <i>DOUBLE</i></dt> 
<dd>Median of beta distribution for methylation level of CHH loci. In range [0..1]. Default: <i>0.05</i>.</dd> 
<dt><b>--meth-chh-sigma</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of beta distribution for methylation level of CHH loci. In range [0..1]. Default: <i>0.005</i>.</dd>
</dl> <h2>VCF VARIANT NOTES</h2>
<p>If the option <b>--input-vcf</b>/<b>-iv</b> is given then the given VCF file is read and the variants are applied to the input reference file. If it is not given then the input reference file is taken verbatimly for simulating reads.</p>
<p>There are some restrictions on the VCF file and the application of the variants to the reference will fail if the VCF file is non-conforming. VCF files from the <i>mason_variator</i> program are guaranteed to be read.</p>
<p>Only the haplotypes of the first individual will be generated.</p>
