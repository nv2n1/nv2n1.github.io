---
title: "gffutils-cli-create(1)"
name: "gffutils-cli-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gffutils-cli-create/"
description: "gffutils-cli_create – Create a database"
---

<p>gffutils-cli_create – Create a database</p> <h2>DESCRIPTION</h2>
<p>usage: gffutils-cli create [-h] [-o OUTPUT] [-f] [-q] [-m MERGE]</p>
<dl> 
<dt>[--disable-infer-genes]</dt> 
<dd>[--disable-infer-transcripts] filename</dd>
</dl>
<p>Create a database.</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>GFF or GTF file to use</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>Database to create. Default is to append &quot;.db&quot; to the end of the input filename (default: -)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite an existing database (default: False)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress the reporting of timing information when creating the database (default: False)</dd> 
<dt><b>-m</b>, <b>--merge</b> MERGE</dt> 
<dd>Merge strategy to be used if if duplicate IDs are found. (default: 'merge')</dd> 
<dt><b>--disable-infer-genes</b></dt> 
<dd>Disable inferring of gene extents for GTF files. Use this if your GTF file already has &quot;gene&quot; featuretypes (default: False)</dd> 
<dt><b>--disable-infer-transcripts</b></dt> 
<dd>Disable inferring of transcript extents for GTF files. Use this if your GTF file already has &quot;transcript&quot; featuretypes (default: False)</dd>
</dl>
