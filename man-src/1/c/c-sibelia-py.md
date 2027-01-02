---
title: "C-Sibelia.py(1)"
name: "c-sibelia-py"
section: "1"
letter: "c"
url: "/docs/linux/man/1-c-sibelia-py/"
description: "C-Sibelia.py – comparing two microbial genomes"
---

<p>C-Sibelia.py – comparing two microbial genomes</p> <h2>DESCRIPTION</h2>
<p>usage: C-Sibelia.py [-h] [-s PARAMETERS] [-m MINBLOCKSIZE] [-p PROCESSCOUNT]</p>
<dl> 
<dt>[-i MAXITERATIONS] [--maf MAF] [-v VARIANT] [-u UNMAPPED]</dt> 
<dd>[--debug] [-t TEMPDIR | <b>-o</b> OUTDIR] reference assembly</dd>
</dl>
<p>A tool for comparing two microbial genomes.</p> <h3>positional arguments:</h3>
<dl> 
<dt>reference</dt> 
<dd>A multi-FASTA file with the reference genome</dd> 
<dt>assembly</dt> 
<dd>A multi-FASTA file with the assembly genome</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b> PARAMETERS, <b>--parameters</b> PARAMETERS</dt> 
<dd>Parameters set, used for the simplification. Option &quot;loose&quot; produces fewer blocks, but they are larger (&quot;fine&quot; is opposite). (default: fine)</dd> 
<dt><b>-m</b> MINBLOCKSIZE, <b>--minblocksize</b> MINBLOCKSIZE</dt> 
<dd>Minimum size of a synteny block (default: 500)</dd> 
<dt><b>-p</b> PROCESSCOUNT, <b>--processcount</b> PROCESSCOUNT</dt> 
<dd>Number of running processes (default: 1)</dd> 
<dt><b>-i</b> MAXITERATIONS, <b>--maxiterations</b> MAXITERATIONS</dt> 
<dd>Maximum number of iterations during a stage of simplification (default: 4)</dd> 
<dt><b>--maf</b> MAF</dt> 
<dd>Output file for storing alignments in MAF format (default: None)</dd> 
<dt><b>-v</b> VARIANT, <b>--variant</b> VARIANT</dt> 
<dd>Output file with detected variants (default: variant.vcf)</dd> 
<dt><b>-u</b> UNMAPPED, <b>--unmapped</b> UNMAPPED</dt> 
<dd>Output file for storing unmapped insertions in text format (default: None)</dd> 
<dt><b>--debug</b></dt> 
<dd>Generate output in text files (default: False)</dd> 
<dt><b>-t</b> TEMPDIR, <b>--tempdir</b> TEMPDIR</dt> 
<dd>Directory for temporary files (default: None)</dd> 
<dt><b>-o</b> OUTDIR, <b>--outdir</b> OUTDIR</dt> 
<dd>Directory for synteny block output files (default: None)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
