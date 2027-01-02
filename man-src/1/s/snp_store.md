---
title: "snp_store(1)"
name: "snp_store"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snp_store/"
description: "snp_store – SnpStore"
---

<p>snp_store – SnpStore</p> <h2>SYNOPSIS</h2>
<pre><code>snp_store [OPTIONS] &lt;GENOME FILE&gt; &lt;ALIGNMENT FILE&gt; [&lt;ALIGNMENT FILE&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>SNP and Indel Calling in Mapped Read Data.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>GENOME</b> <i>INPUT_FILE</i></dt> 
<dd>A reference genome file. Valid filetypes are: <i>.fasta</i> and <i>.fa</i>.</dd> 
<dt><b>ALIGNMENTS</b> List of <i>INPUT_FILE</i>'s</dt> 
<dd>Read alignment file(s) sorted by genomic position. Valid filetypes are: <i>.sam[.*]</i>, <i>.gff</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>SNP output file (mandatory). Valid filetype is: <i>.vcf</i>.</dd> 
<dt><b>-osc</b>, <b>--only-successful-candidates</b></dt> 
<dd>Output only successfully called SNP candidates. Default: Output all candidates.</dd> 
<dt><b>-dc</b>, <b>--dont-clip</b></dt> 
<dd>Ignore clip tags in gff. Default: off.</dd> 
<dt><b>-mu</b>, <b>--multi</b></dt> 
<dd>Keep non-unique fragmentStore.alignedReadStore. Default: off.</dd> 
<dt><b>-hq</b>, <b>--hide-qualities</b></dt> 
<dd>Only show coverage (no qualities) in SNP output file. Default: off.</dd> 
<dt><b>-sqo</b>, <b>--solexa-qual-offset</b></dt> 
<dd>Base qualities are encoded as char value - 64 (instead of char - 33).</dd> 
<dt><b>-id</b>, <b>--indel-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output file for called indels in gff format. Default: off. Valid filetype is: <i>.gff</i>.</dd> 
<dt><b>-m</b>, <b>--method</b> <i>STRING</i></dt> 
<dd>Set method used for SNP calling either threshold based or Maq method. One of <i>thresh</i> and <i>maq</i>. Default: <i>maq</i>.</dd> 
<dt><b>-mp</b>, <b>--max-pile</b> <i>INTEGER</i></dt> 
<dd>Maximal number of matches allowed to pile up at the same genome position. In range [1..inf]. Default: <i>1</i>.</dd> 
<dt><b>-mmp</b>, <b>--merged-max-pile</b></dt> 
<dd>Do pile up correction on merged lanes. Default: off.</dd> 
<dt><b>-mc</b>, <b>--min-coverage</b> <i>INTEGER</i></dt> 
<dd>Minimal required number of reads covering a candidate position. In range [1..inf]. Default: <i>5</i>.</dd> 
<dt><b>-fc</b>, <b>--force-call</b> <i>INTEGER</i></dt> 
<dd>Always call base if count is &gt;= fc, ignore other parameters. Default: off. In range [1..inf]. Default: <i>10</i>.</dd> 
<dt><b>-oa</b>, <b>--orientation-aware</b></dt> 
<dd>Distinguish between forward and reverse reads. Default: off.</dd> 
<dt><b>-mpr</b>, <b>--max-polymer-run</b> <i>INTEGER</i></dt> 
<dd>Discard indels in homopolymer runs longer than mpr. In range [0..inf]. Default: <i>100</i>.</dd> 
<dt><b>-dp</b>, <b>--diff-pos</b> <i>INTEGER</i></dt> 
<dd>Minimal number of different read positions supporting the mutation. In range [0..inf]. Default: <i>0</i>.</dd> 
<dt><b>-eb</b>, <b>--exclude-border</b> <i>INTEGER</i></dt> 
<dd>Exclude read positions within eb base pairs of read borders for SNV calling. Default: off. In range [0..inf]. Default: <i>0</i>.</dd> 
<dt><b>-su</b>, <b>--suboptimal</b></dt> 
<dd>Keep suboptimal reads. Default: off</dd> 
<dt><b>-re</b>, <b>--realign</b></dt> 
<dd>Realign reads around indel candidates. Default: off</dd> 
<dt><b>-pws</b>, <b>--parse-window-size</b> <i>INTEGER</i></dt> 
<dd>Genomic window size for parsing reads (concerns memory consumption, choose smaller windows for higher coverage). In range [1..inf]. Default: <i>1000000</i>.</dd>
</dl> <h3>Threshold method related:</h3>
<dl> 
<dt><b>-mm</b>, <b>--min-mutations</b> <i>INTEGER</i></dt> 
<dd>Minimal number of observed mutations for mutation to be called. In range [1..inf]. Default: <i>3</i>.</dd> 
<dt><b>-pt</b>, <b>--perc-threshold</b> <i>DOUBLE</i></dt> 
<dd>Minimal percentage of mutational base for mutation to be called. In range [0..inf]. Default: <i>0.25</i>.</dd> 
<dt><b>-mq</b>, <b>--min-quality</b> <i>DOUBLE</i></dt> 
<dd>Minimal average quality of mutational base for mutation to be called. In range [0..inf]. Default: <i>10</i>.</dd>
</dl> <h3>Maq method related:</h3>
<dl> 
<dt><b>-th</b>, <b>--theta</b> <i>DOUBLE</i></dt> 
<dd>Dependency coefficient. In range [0..inf]. Default: <i>0.85</i>.</dd> 
<dt><b>-hr</b>, <b>--hetero-rate</b> <i>DOUBLE</i></dt> 
<dd>Heterozygote rate. In range [0..1]. Default: <i>0.001</i>.</dd> 
<dt><b>-mmq</b>, <b>--min-map-quality</b> <i>INTEGER</i></dt> 
<dd>Minimum base call (mapping) quality for a match to be considered. In range [0..inf]. Default: <i>1</i>.</dd> 
<dt><b>-ch</b>, <b>--corrected-het</b></dt> 
<dd>Use amplification bias corrected distribution for heterozygotes. Default: off.</dd> 
<dt><b>-maf</b>, <b>--mean-alleleFreq</b> <i>DOUBLE</i></dt> 
<dd>Mean ref allele frequency in heterozygotes. In range [0..inf]. Default: <i>0.51</i>.</dd> 
<dt><b>-ac</b>, <b>--amp-cycles</b> <i>INTEGER</i></dt> 
<dd>Number of amplification cycles. In range [0..inf]. Default: <i>18</i>.</dd> 
<dt><b>-ae</b>, <b>--amp-efficiency</b> <i>DOUBLE</i></dt> 
<dd>Polymerase efficiency, probability of amplification. In range [0..1]. Default: <i>0.3</i>.</dd> 
<dt><b>-in</b>, <b>--initial-N</b> <i>INTEGER</i></dt> 
<dd>Initial allele population size. In range [0..inf]. Default: <i>10</i>.</dd> 
<dt><b>-mec</b>, <b>--min-explained-column</b> <i>DOUBLE</i></dt> 
<dd>Minimum fraction of alignment column reads explained by genotype call. In range [0..1]. Default: <i>0.8</i>.</dd>
</dl> <h3>Indel calling options:</h3>
<dl> 
<dt><b>-it</b>, <b>--indel-threshold</b> <i>INTEGER</i></dt> 
<dd>Minimal number of indel-supporting reads required for indel calling. In range [1..inf]. Default: <i>3</i>.</dd> 
<dt><b>-ipt</b>, <b>--indel-perc-threshold</b> <i>DOUBLE</i></dt> 
<dd>Minimal ratio of indel-supporting/covering reads for indel to be called. In range [0..1]. Default: <i>0.25</i>.</dd> 
<dt><b>-iqt</b>, <b>--indel-quality-thresh</b> <i>INTEGER</i></dt> 
<dd>Minimal average quality of inserted base/deletion-neighboring bases for indel to be called. In range [0..inf]. Default: <i>1</i>.</dd> 
<dt><b>-bsi</b>, <b>--both-strands-indel</b></dt> 
<dd>Both strands need to be observed for indel to be called. Default: off.</dd> 
<dt><b>-ebi</b>, <b>--exclude-border-indel</b> <i>INTEGER</i></dt> 
<dd>Same as option -eb but for indel candidates. In range [0..inf]. Default: <i>0</i>.</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-lf</b>, <b>--log-file</b> <i>STRING</i></dt> 
<dd>Write log to FILE.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Enable very verbose output.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Set verbosity to a minimum.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>snp_store</b> <b>-mc</b> <b>2</b> <b>-it</b> <b>2</b> <b>exampleGenome.fa</b> <b>exampleReads.gff</b> <b>-o</b> <b>exampleSNPs.vcf</b> <b>-id</b> <b>exampleIndels.gff</b></dt> 
<dd>Call SNPs and indels of a low-coverage example (minimum coverage and indel threshold were reduced to 2).</dd> 
<dt><b>snp_store</b> <b>-re</b> <b>-mc</b> <b>2</b> <b>-it</b> <b>2</b> <b>exampleGenome.fa</b> <b>exampleReads.gff</b> <b>-o</b> <b>exampleSNPs.vcf</b> <b>-id</b> <b>exampleIndels.gff</b></dt> 
<dd>Computes a realignment before variant calling. Now, the two 1bp insertions should have been merged into one 2bp insertion.</dd>
</dl>
