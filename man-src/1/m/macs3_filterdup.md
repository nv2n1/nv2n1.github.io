---
title: "macs3_filterdup(1)"
name: "macs3_filterdup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_filterdup/"
description: "mac3_filterdup – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_filterdup – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 filterdup [-h] <b>-i</b> IFILE [IFILE ...]</p>
<dl> 
<dt>[-f {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE}]</dt> 
<dd>[-g GSIZE] [-s TSIZE] [-p PVALUE] [--keep-dup KEEPDUPLICATES] [--buffer-size BUFFER_SIZE] [--verbose VERBOSE] [--outdir OUTDIR] [-o OUTPUTFILE] [-d]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE [IFILE ...]</dt> 
<dd>Alignment file. If multiple files are given as '-t A B C', then they will all be read and combined. REQUIRED.</dd> 
<dt><b>-f</b>, <b>--format</b> {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE}</dt> 
<dd>Format of tag file, &quot;AUTO&quot;, &quot;BED&quot;, &quot;ELAND&quot;, &quot;ELANDMULTI&quot;, &quot;ELANDEXPORT&quot;, &quot;SAM&quot;, &quot;BAM&quot;, &quot;BOWTIE&quot;, &quot;BAMPE&quot;, or &quot;BEDPE&quot;. The default AUTO option will let MACS3 guess which format the file is. Please check the definition in README file for each specific format. DEFAULT: &quot;AUTO&quot;</dd> 
<dt><b>-g</b>, <b>--gsize</b> GSIZE</dt> 
<dd>Effective genome size. It can be 1.0e+9 or 1000000000, or shortcuts:'hs' for human (2,913,022,398), 'mm' for mouse (2,652,783,500), 'ce' for C. elegans (100,286,401) and 'dm' for fruitfly (142,573,017), Default:hs. The effective genome size numbers for the above four species are collected from Deeptools https: //deeptools.readthedocs.io/en/develop/content/feature/ effectiveGenomeSize.html Please refer to deeptools to define the best genome size you plan to use.</dd> 
<dt><b>-s</b>, <b>--tsize</b> TSIZE</dt> 
<dd>Tag size. This will override the auto detected tag size. DEFAULT: Not set</dd> 
<dt><b>-p</b>, <b>--pvalue</b> PVALUE</dt> 
<dd>Pvalue cutoff for binomial distribution test. DEFAULT:1e-5</dd> 
<dt><b>--keep-dup</b> KEEPDUPLICATES</dt> 
<dd>It controls the 'macs3 filterdup' behavior towards duplicate tags/pairs at the exact same location <b>--</b> the same coordination and the same strand. The 'auto' option makes 'macs3 filterdup' calculate the maximum tags at the exact same location based on binomal distribution using given <b>-p</b> as pvalue cutoff; and the 'all' option keeps every tags (useful if you only want to convert formats). If an integer is given, at most this number of tags will be kept at the same location. Note, MACS3 callpeak function uses KEEPDUPLICATES=1 as default. Note, if you've used samtools or picard to flag reads as 'PCR/Optical duplicate' in bit 1024, MACS3 will still read them although the reads may be decided by MACS3 as duplicate later. Default: auto</dd> 
<dt><b>--buffer-size</b> BUFFER_SIZE</dt> 
<dd>Buffer size for incrementally increasing internal array size to store reads alignment information. In most cases, you don't have to change this parameter. However, if there are large number of chromosomes/contigs/scaffolds in your alignment, it's recommended to specify a smaller buffer size in order to decrease memory usage (but it will take longer time to read alignment files). Minimum memory requested for reading an alignment file is about # of CHROMOSOME * BUFFER_SIZE * 8 Bytes. DEFAULT: 100000</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. If you want to know where are the duplicate reads, use 3. DEFAULT:2</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-o</b>, <b>--ofile</b> OUTPUTFILE</dt> 
<dd>Output BED file name. If not specified, will write to standard output. Note, if the input format is BAMPE or BEDPE, the output will be in BEDPE format. DEFAULT: stdout</dd> 
<dt><b>-d</b>, <b>--dry-run</b></dt> 
<dd>When set, filterdup will only output numbers instead of writing output files, including maximum allowable duplicates, total number of reads before filtering, total number of reads after filtering, and redundant rate. Default: not set</dd>
</dl>
