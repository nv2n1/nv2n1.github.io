---
title: "iva_qc_make_db(1)"
name: "iva_qc_make_db"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iva_qc_make_db/"
description: "iva_qc_make_db – make a database as input for iva_qc"
---

<p>iva_qc_make_db – make a database as input for iva_qc</p> <h2>DESCRIPTION</h2>
<p>usage: iva_qc_make_db [options] &lt;output directory&gt;</p> <h3>positional arguments:</h3>
<dl> 
<dt>Directory_name</dt> 
<dd>Name of output directory</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--add_to_ref</b> Filename</dt> 
<dd>Filename of Genbank IDs or GI numbers to be added to database. Format is: whitespace separated list of GI numbers on each line. One line defines one genome (e.g. flu is 8 segments, so put 8 GI numbers on one line for one flu reference)</dd> 
<dt><b>--skip_viruses</b></dt> 
<dd>Do not run kraken-build <b>--download-library</b> viruses when building the database. If this option used, then <b>--add_to_ref</b> must also be used</dd> 
<dt><b>--threads</b> INT</dt> 
<dd>Number of threads to use [1]</dd> 
<dt><b>--minimizer_len</b> INT</dt> 
<dd>Number to pass to kraken-build minimizer_len option [13]</dd> 
<dt><b>--max_db_size</b> INT</dt> 
<dd>Number to pass to kraken-build max_db_size option [3]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
