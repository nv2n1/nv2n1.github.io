---
title: "macs3_randsample(1)"
name: "macs3_randsample"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_randsample/"
description: "mac3_randsample – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_randsample – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 randsample [-h] <b>-i</b> IFILE [IFILE ...] (<b>-p</b> PERCENTAGE | <b>-n</b> NUMBER)</p>
<dl> 
<dt>[--seed SEED] [-o OUTPUTFILE] [--outdir OUTDIR]</dt> 
<dd>[-s TSIZE] [-f {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE}] [--buffer-size BUFFER_SIZE] [--verbose VERBOSE]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE [IFILE ...]</dt> 
<dd>Alignment file. If multiple files are given as '-t A B C', then they will all be read and combined. REQUIRED.</dd> 
<dt><b>-p</b>, <b>--percentage</b> PERCENTAGE</dt> 
<dd>Percentage of tags you want to keep. Input 80.0 for 80%. This option can't be used at the same time with <b>-n</b>/--num. If the setting is 100, it will keep all the reads and convert any format that MACS3 supports into BED or BEDPE (if input is BAMPE) format. REQUIRED</dd> 
<dt><b>-n</b>, <b>--number</b> NUMBER</dt> 
<dd>Number of tags you want to keep. Input 8000000 or 8e+6 for 8 million. This option can't be used at the same time with <b>-p</b>/--percent. Note that the number of tags in output is approximate as the number specified here. REQUIRED</dd> 
<dt><b>--seed</b> SEED</dt> 
<dd>Set the random seed while down sampling data. Must be a non-negative integer in order to be effective. If you want more reproducible results, please specify a random seed and record it.DEFAULT: not set</dd> 
<dt><b>-o</b>, <b>--ofile</b> OUTPUTFILE</dt> 
<dd>Output BED file name. If not specified, will write to standard output. Note, if the input format is BAMPE or BEDPE, the output will be in BEDPE format. DEFAULT: stdout</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-s</b>, <b>--tsize</b> TSIZE</dt> 
<dd>Tag size. This will override the auto detected tag size. DEFAULT: Not set</dd> 
<dt><b>-f</b>, <b>--format</b> {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE}</dt> 
<dd>Format of tag file, &quot;AUTO&quot;, &quot;BED&quot; or &quot;ELAND&quot; or &quot;ELANDMULTI&quot; or &quot;ELANDEXPORT&quot; or &quot;SAM&quot; or &quot;BAM&quot; or &quot;BOWTIE&quot; or &quot;BAMPE&quot; or &quot;BEDPE&quot;. The default AUTO option will macs3 randsample decide which format the file is. Please check the definition in README file if you choose ELAND/ELANDMULTI/ELANDEXPORT/SAM/BAM/BOWTIE or BAMPE/BEDPE. DEFAULT: &quot;AUTO&quot;</dd> 
<dt><b>--buffer-size</b> BUFFER_SIZE</dt> 
<dd>Buffer size for incrementally increasing internal array size to store reads alignment information. In most cases, you don't have to change this parameter. However, if there are large number of chromosomes/contigs/scaffolds in your alignment, it's recommended to specify a smaller buffer size in order to decrease memory usage (but it will take longer time to read alignment files). Minimum memory requested for reading an alignment file is about # of CHROMOSOME * BUFFER_SIZE * 8 Bytes. DEFAULT: 100000</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. If you want to know where are the duplicate reads, use 3. DEFAULT:2</dd>
</dl>
