---
title: "macs3_pileup(1)"
name: "macs3_pileup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_pileup/"
description: "mac3_pileup – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_pileup – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 pileup [-h] <b>-i</b> IFILE [IFILE ...] <b>-o</b> OUTPUTFILE [--outdir OUTDIR]</p>
<dl> 
<dt>[-f {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE,FRAG}]</dt> 
<dd>[--barcodes BARCODEFILE] [--max-count MAXCOUNT] [-B] [--extsize EXTSIZE] [--buffer-size BUFFER_SIZE] [--verbose VERBOSE]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE [IFILE ...]</dt> 
<dd>Alignment file. If multiple files are given as '-t A B C', then they will all be read and combined. REQUIRED.</dd> 
<dt><b>-o</b>, <b>--ofile</b> OUTPUTFILE</dt> 
<dd>Output bedGraph file name. If not specified, will write to standard output. REQUIRED.</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-f</b>, <b>--format</b> {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE,FRAG}</dt> 
<dd>Format of tag file, &quot;AUTO&quot;, &quot;BED&quot;, &quot;ELAND&quot;, &quot;ELANDMULTI&quot;, &quot;ELANDEXPORT&quot;, &quot;SAM&quot;, &quot;BAM&quot;, &quot;BOWTIE&quot;, &quot;BAMPE&quot;, &quot;BEDPE&quot;, or &quot;FRAG&quot;. The default AUTO option will let 'macs3 pileup' decide which format the file is. DEFAULT: &quot;AUTO&quot;, MACS3 will pick a format from &quot;AUTO&quot;, &quot;BED&quot;, &quot;ELAND&quot;, &quot;ELANDMULTI&quot;, &quot;ELANDEXPORT&quot;, &quot;SAM&quot;, &quot;BAM&quot; and &quot;BOWTIE&quot;. If the format is BAMPE, BEDPE or FRAG, please specify it explicitly. Please note that when the format is BAMPE, BEDPE or FRAG, the <b>-B</b> and <b>--extsize</b> options would be ignored, and MACS3 will process the input in Paired-End mode.</dd> 
<dt><b>--barcodes</b> BARCODEFILE</dt> 
<dd>A plain text file containing the barcodes for the fragment file while the format is 'FRAG'. Won't have any effect if the format is not 'FRAG'. Each row in the file should only have the barcode string. MACS3 will extract only the fragments for the specified barcodes.</dd> 
<dt><b>--max-count</b> MAXCOUNT</dt> 
<dd>In the FRAG format file, the fifth column indicates the count of fragments found at the exact same location from the same barcode. By default, MACS3 treats each fragment count as indicated. However, if this option is enabled and set as a positive integer, MACS3 will not count more than the specified number. If this is set as 0, MACS3 will behave as the default setting to keep all counts. Please note that `callpeak <b>-f</b> FRAG <b>--max-count</b> 1` is supposed to generate the same result as `callpeak <b>-f</b> BEDPE <b>--keep-dup</b> all` on fragment files. This option will be ignored if the format is not FRAG.</dd> 
<dt><b>-B</b>, <b>--both-direction</b></dt> 
<dd>By default, any read will be extended towards downstream direction by extension size. So it's [0,size-1] (1-based index system) for plus strand read and [-size+1,0] for minus strand read where position 0 is 5' end of the aligned read. Default behavior can simulate MACS3 way of piling up ChIP sample reads where extension size is set as fragment size/d. If this option is set as on, aligned reads will be extended in both upstream and downstream directions by extension size. It means [-size,size] where 0 is the 5' end of a aligned read. It can partially simulate MACS3 way of piling up control reads. However MACS3 local bias is calculated by maximizing the expected pileup over a ChIP fragment size/d estimated from 10kb, 1kb, d and whole genome background. This option will be ignored when the format is set as BAMPE, BEDPE, or FRAG. DEFAULT: False</dd> 
<dt><b>--extsize</b> EXTSIZE</dt> 
<dd>The extension size in bps. Each alignment read will become a EXTSIZE of fragment, then be piled up. Check description for <b>-B</b> for detail. It's twice the `shiftsize` in old MACSv1 language. This option will be ignored when the format is set as BAMPE, BEDPE or FRAG. DEFAULT: 200</dd> 
<dt><b>--buffer-size</b> BUFFER_SIZE</dt> 
<dd>Buffer size for incrementally increasing internal array size to store reads alignment information. In most cases, you don't have to change this parameter. However, if there are large number of chromosomes/contigs/scaffolds in your alignment, it's recommended to specify a smaller buffer size in order to decrease memory usage (but it will take longer time to read alignment files). Minimum memory requested for reading an alignment file is about # of CHROMOSOME * BUFFER_SIZE * 8 Bytes. DEFAULT: 100000</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. If you want to know where are the duplicate reads, use 3. DEFAULT:2</dd>
</dl>
