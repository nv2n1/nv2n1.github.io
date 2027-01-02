---
title: "macs3_refinepeak(1)"
name: "macs3_refinepeak"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_refinepeak/"
description: "mac3_refinepeak – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_refinepeak – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 refinepeak [-h] <b>-b</b> BEDFILE <b>-i</b> IFILE [IFILE ...]</p>
<dl> 
<dt>[-f {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE}]</dt> 
<dd>[-c CUTOFF] [-w WINDOWSIZE] [--buffer-size BUFFER_SIZE] [--verbose VERBOSE] [--outdir OUTDIR] (<b>-o</b> OFILE | <b>--o-prefix</b> OPREFIX)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b> BEDFILE</dt> 
<dd>Candidate peak file in BED format. REQUIRED.</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE [IFILE ...]</dt> 
<dd>ChIP-seq alignment file. If multiple files are given as '-t A B C', then they will all be read and combined. Note that pair-end data is not supposed to work with this command. REQUIRED.</dd> 
<dt><b>-f</b>, <b>--format</b> {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE}</dt> 
<dd>Format of tag file, &quot;AUTO&quot;, &quot;BED&quot; or &quot;ELAND&quot; or &quot;ELANDMULTI&quot; or &quot;ELANDEXPORT&quot; or &quot;SAM&quot; or &quot;BAM&quot; or &quot;BOWTIE&quot;. The default AUTO option will let 'macs3 refinepeak' decide which format the file is. Please check the definition in README file if you choose ELAND/ELANDMULTI/ELANDEXPORT/SAM/BAM/BOWTIE. DEFAULT: &quot;AUTO&quot;</dd> 
<dt><b>-c</b>, <b>--cutoff</b> CUTOFF</dt> 
<dd>Cutoff. Regions with SPP wtd score lower than cutoff will not be considerred. DEFAULT: 5</dd> 
<dt><b>-w</b>, <b>--window-size</b> WINDOWSIZE</dt> 
<dd>Scan window size on both side of the summit (default: 100bp)</dd> 
<dt><b>--buffer-size</b> BUFFER_SIZE</dt> 
<dd>Buffer size for incrementally increasing internal array size to store reads alignment information. In most cases, you don't have to change this parameter. However, if there are large number of chromosomes/contigs/scaffolds in your alignment, it's recommended to specify a smaller buffer size in order to decrease memory usage (but it will take longer time to read alignment files). Minimum memory requested for reading an alignment file is about # of CHROMOSOME * BUFFER_SIZE * 8 Bytes. DEFAULT: 100000</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. If you want to know where are the duplicate reads, use 3. DEFAULT:2</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE</dt> 
<dd>Output file name. Mutually exclusive with <b>--o-prefix</b>.</dd> 
<dt><b>--o-prefix</b> OPREFIX</dt> 
<dd>Output file prefix. Mutually exclusive with <b>-o</b>/--ofile.</dd>
</dl>
