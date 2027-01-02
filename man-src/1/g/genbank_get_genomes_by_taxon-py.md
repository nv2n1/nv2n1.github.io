---
title: "genbank_get_genomes_by_taxon.py(1)"
name: "genbank_get_genomes_by_taxon-py"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genbank_get_genomes_by_taxon-py/"
description: "genbank_get_genomes_by_taxon.py – genbank get genomes by taxon"
---

<p>genbank_get_genomes_by_taxon.py – genbank get genomes by taxon</p> <h2>DESCRIPTION</h2>
<p>usage: genbank_get_genomes_by_taxon.py [-h] <b>-o</b> OUTDIRNAME [-t TAXON] [-v] [-f]</p>
<dl> 
<dt>[--noclobber] [-l LOGFILE]</dt> 
<dd>[--format FORMAT] <b>--email</b> EMAIL [--retries RETRIES] [--batchsize BATCHSIZE] [--timeout TIMEOUT]</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b> OUTDIRNAME, <b>--outdir</b> OUTDIRNAME</dt> 
<dd>Output directory (required)</dd> 
<dt><b>-t</b> TAXON, <b>--taxon</b> TAXON</dt> 
<dd>NCBI taxonomy ID</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Give verbose output</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force file overwriting</dd> 
<dt><b>--noclobber</b></dt> 
<dd>Don't nuke existing files</dd> 
<dt><b>-l</b> LOGFILE, <b>--logfile</b> LOGFILE</dt> 
<dd>Logfile location</dd> 
<dt><b>--format</b> FORMAT</dt> 
<dd>Output file format [gbk|fasta]</dd> 
<dt><b>--email</b> EMAIL</dt> 
<dd>Email associated with NCBI queries (required)</dd> 
<dt><b>--retries</b> RETRIES</dt> 
<dd>Number of Entrez retry attempts per request.</dd> 
<dt><b>--batchsize</b> BATCHSIZE</dt> 
<dd>Entrez record return batch size</dd> 
<dt><b>--timeout</b> TIMEOUT</dt> 
<dd>Timeout for URL connection (s)</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
