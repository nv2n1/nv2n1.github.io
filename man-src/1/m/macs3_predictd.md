---
title: "macs3_predictd(1)"
name: "macs3_predictd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_predictd/"
description: "mac3_predictd – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_predictd – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 predictd [-h] <b>-i</b> IFILE [IFILE ...]</p>
<dl> 
<dt>[-f {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE}]</dt> 
<dd>[-g GSIZE] [-s TSIZE] [--bw BW] [--d-min D_MIN] [-m MFOLD MFOLD] [--outdir OUTDIR] [--rfile RFILE] [--buffer-size BUFFER_SIZE] [--verbose VERBOSE]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE [IFILE ...]</dt> 
<dd>ChIP-seq alignment file. If multiple files are given as '-t A B C', then they will all be read and combined. REQUIRED.</dd> 
<dt><b>-f</b>, <b>--format</b> {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE}</dt> 
<dd>Format of tag file, &quot;AUTO&quot;, &quot;BED&quot; or &quot;ELAND&quot; or &quot;ELANDMULTI&quot; or &quot;ELANDEXPORT&quot; or &quot;SAM&quot; or &quot;BAM&quot; or &quot;BOWTIE&quot; or &quot;BAMPE&quot; or &quot;BEDPE&quot;. The default AUTO option will let MACS decide which format the file is. However, if you want to decide the average insertion size/fragment size from PE data such as BEDPE or BAMPE, please specify the format as BAMPE or BEDPE since MACS3 won't automatically recognize three two formats with <b>-f</b> AUTO. Please be aware that in PE mode, <b>-g</b>, <b>-s</b>, <b>--bw</b>, <b>--d-min</b>, <b>-m</b>, and <b>--rfile</b> have NO effect. DEFAULT: &quot;AUTO&quot;</dd> 
<dt><b>-g</b>, <b>--gsize</b> GSIZE</dt> 
<dd>Effective genome size. It can be 1.0e+9 or 1000000000, or shortcuts:'hs' for human (2,913,022,398), 'mm' for mouse (2,652,783,500), 'ce' for C. elegans (100,286,401) and 'dm' for fruitfly (142,573,017), Default:hs. The effective genome size numbers for the above four species are collected from Deeptools https: //deeptools.readthedocs.io/en/develop/content/feature/ effectiveGenomeSize.html Please refer to deeptools to define the best genome size you plan to use.</dd> 
<dt><b>-s</b>, <b>--tsize</b> TSIZE</dt> 
<dd>Tag size. This will override the auto detected tag size. DEFAULT: Not set</dd> 
<dt><b>--bw</b> BW</dt> 
<dd>Band width for picking regions to compute fragment size. This value is only used while building the shifting model. DEFAULT: 300</dd> 
<dt><b>--d-min</b> D_MIN</dt> 
<dd>Minimum fragment size in basepair. Any predicted fragment size less than this will be excluded. DEFAULT: 20</dd> 
<dt><b>-m</b>, <b>--mfold</b> MFOLD MFOLD</dt> 
<dd>Select the regions within MFOLD range of highconfidence enrichment ratio against background to build model. Fold-enrichment in regions must be lower than upper limit, and higher than the lower limit. Use as &quot;-m 10 30&quot;. DEFAULT:5 50</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>--rfile</b> RFILE</dt> 
<dd>PREFIX of filename of R script for drawing X-correlation figure. DEFAULT:'predictd_model.R' and R file will be predicted_model.R</dd> 
<dt><b>--buffer-size</b> BUFFER_SIZE</dt> 
<dd>Buffer size for incrementally increasing internal array size to store reads alignment information. In most cases, you don't have to change this parameter. However, if there are large number of chromosomes/contigs/scaffolds in your alignment, it's recommended to specify a smaller buffer size in order to decrease memory usage (but it will take longer time to read alignment files). Minimum memory requested for reading an alignment file is about # of CHROMOSOME * BUFFER_SIZE * 8 Bytes. DEFAULT: 100000</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd>
</dl>
