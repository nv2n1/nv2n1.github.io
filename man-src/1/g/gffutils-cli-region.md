---
title: "gffutils-cli-region(1)"
name: "gffutils-cli-region"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gffutils-cli-region/"
description: "gffutils-cli_region – Returns features within provided genomic coordinates"
---

<p>gffutils-cli_region – Returns features within provided genomic coordinates</p> <h2>DESCRIPTION</h2>
<p>usage: gffutils-cli region [-h] db region</p>
<p>Returns features within provided genomic coordinates.</p> <h3>positional arguments:</h3>
<dl> 
<dt>db</dt> 
<dd>Database to use. If a GFF or GTF file is provided instead for this argument, a database will be created for you. This can take some time (several minutes), so it's best to create one ahead of time.</dd> 
<dt>region</dt> 
<dd>Genomic coordinates of the form &quot;chrom:start-stop&quot;</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
