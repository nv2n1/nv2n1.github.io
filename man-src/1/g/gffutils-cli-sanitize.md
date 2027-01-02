---
title: "gffutils-cli-sanitize(1)"
name: "gffutils-cli-sanitize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gffutils-cli-sanitize/"
description: "gffutils-cli_sanitize – Sanitize a GFF file"
---

<p>gffutils-cli_sanitize – Sanitize a GFF file</p> <h2>DESCRIPTION</h2>
<p>usage: gffutils-cli sanitize [-h] [--in-memory] [--in-place] filename</p>
<p>Sanitize a GFF file. Might get merged with clean feature later.</p>
<p>Cleans and adds useful annotations to a GFF file:</p>
<dl> 
 
<dd>- Ensures that start &gt; end in all entries - Adds an entry id (eid) to each entry to make files grep-able</dd>
</dl>
<p>Outputs result to stdout unless asked to sanitize in place.</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>GFF or GTF file to use (or GFF database.)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--in-memory</b></dt> 
<dd>Load GFF into memory for processing. (default: True)</dd> 
<dt><b>--in-place</b></dt> 
<dd>Sanitize file in-place: overwrites current file with sanitized version. (default: False)</dd>
</dl>
