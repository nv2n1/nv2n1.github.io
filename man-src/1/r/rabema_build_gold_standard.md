---
title: "rabema_build_gold_standard(1)"
name: "rabema_build_gold_standard"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabema_build_gold_standard/"
description: "rabema_build_gold_standard – RABEMA Gold Standard Builder"
---

<p>rabema_build_gold_standard – RABEMA Gold Standard Builder</p> <h2>SYNOPSIS</h2>
<pre><code>rabema_build_gold_standard [OPTIONS] --out-gsi OUT.gsi --reference REF.fa --in-bam PERFECT.{sam,bam}</code></pre><h2>DESCRIPTION</h2>
<p>This program allows one to build a RABEMA gold standard. The input is a reference FASTA file and a perfect SAM/BAM map (e.g. created using RazerS 3 in full-sensitivity mode).</p>
<p>The input SAM/BAM file must be <i>sorted by coordinate</i>. The program will create a FASTA index file <i>REF.fa.fai</i> for fast random access to the reference.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Enable even more verbose output.</dd>
</dl> <h3>Input / Output:</h3>
<dl> 
<dt><b>-o</b>, <b>--out-gsi</b> <i>OUTPUT_FILE</i></dt> 
<dd>Path to write the resulting GSI file to. Valid filetype is: <i>.gsi[.*]</i>, where * is any of the following extensions: <i>gz</i> for transparent (de)compression.</dd> 
<dt><b>-r</b>, <b>--reference</b> <i>INPUT_FILE</i></dt> 
<dd>Path to load reference FASTA from. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-b</b>, <b>--in-bam</b> <i>INPUT_FILE</i></dt> 
<dd>Path to load the &quot;perfect&quot; SAM/BAM file from. Valid filetypes are: <i>.sam[.*]</i> and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h3>Gold Standard Parameters:</h3>
<dl> 
<dt><b>--oracle-mode</b></dt> 
<dd>Enable oracle mode. This is used for simulated data when the input SAM/BAM file gives exactly one position that is considered as the true sample position.</dd> 
<dt><b>--match-N</b></dt> 
<dd>When set, N matches all characters without penalty.</dd> 
<dt><b>--distance-metric</b> <i>STRING</i></dt> 
<dd>Set distance metric. Valid values: hamming, edit. Default: edit. One of <i>hamming</i> and <i>edit</i>. Default: <i>edit</i>.</dd> 
<dt><b>-e</b>, <b>--max-error</b> <i>INTEGER</i></dt> 
<dd>Maximal error rate to build gold standard for in percent. This parameter is an integer and relative to the read length. In case of oracle mode, the error rate for the read at the sampling position is used and <i>RATE</i> is used as a cutoff threshold. Default: <i>0</i>.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>A return value of 0 indicates success, any other value indicates an error.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>rabema_build_gold_standard</b> <b>-e</b> <i>4</i> <b>-o</b> <i>OUT.gsi</i> <b>-s</b> <i>IN.sam</i> <b>-r</b> <i>REF.fa</i></dt> 
<dd>Build gold standard from a SAM file <i>IN.sam</i> with all mapping locations and a FASTA reference <i>REF.fa</i> to GSI file <i>OUT.gsi</i> with a maximal error rate of <i>4</i>.</dd> 
<dt><b>rabema_build_gold_standard</b> <b>--distance-metric</b> <i>edit</i> <b>-e</b> <i>4</i> <b>-o</b> <i>OUT.gsi</i> <b>-b</b> <i>IN.bam</i> <b>-r</b> <i>REF.fa</i></dt> 
<dd>Same as above, but using Hamming instead of edit distance and BAM as the input.</dd> 
<dt><b>rabema_build_gold_standard</b> <b>--oracle-mode</b> <b>-o</b> <i>OUT.gsi</i> <b>-s</b> <i>IN.sam</i> <b>-r</b> <i>REF.fa</i></dt> 
<dd>Build gold standard from a SAM file <i>IN.sam</i> with the original sample position, e.g. as exported by read simulator Mason.</dd>
</dl> <h2>MEMORY REQUIREMENTS</h2>
<p>From version 1.1, great care has been taken to keep the memory requirements as low as possible. There memory required is two times the size of the largest chromosome plus some constant memory for each match.</p>
<p>For example, the memory usage for 100bp human genome reads at 5% error rate was 1.7GB. Of this, roughly 400GB came from the chromosome and 1.3GB from the matches.</p> <h2>REFERENCES</h2>
<p>M. Holtgrewe, A.-K. Emde, D. Weese and K. Reinert. A Novel And Well-Defined Benchmarking Method For Second Generation Read Mapping, BMC Bioinformatics 2011, 12:210.</p>
<dl> 
<dt><i>https://www.seqan.de/rabema</i></dt> 
<dd>RABEMA Homepage</dd> 
<dt><i>https://www.seqan.de/mason</i></dt> 
<dd>Mason Homepage</dd>
</dl>
