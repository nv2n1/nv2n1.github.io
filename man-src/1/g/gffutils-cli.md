---
title: "gffutils-cli(1)"
name: "gffutils-cli"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gffutils-cli/"
description: "gffutils-cli – Command line interface for python-gffutils."
---

<p>gffutils-cli – Command line interface for python-gffutils.</p> <h2>DESCRIPTION</h2>
<p>usage: gffutils-cli [-h]</p>
<dl> 
 
<dd>{fetch,children,parents,region,create,common,clean,search,sanitize,rmdups} ...</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
 
<dd>{fetch,children,parents,region,create,common,clean,search,sanitize,rmdups}</dd>
</dl>
<dl> 
<dt>fetch</dt> 
<dd>Fetch IDs.</dd> 
<dt>children</dt> 
<dd>Fetch children from the database according to ID.</dd> 
<dt>parents</dt> 
<dd>Fetch parents from the database according to ID.</dd> 
<dt>region</dt> 
<dd>Returns features within provided genomic coordinates.</dd> 
<dt>create</dt> 
<dd>Create a database.</dd> 
<dt>common</dt> 
<dd>Identify child features in common (e.g., common exons across multiple isoforms)</dd> 
<dt>clean</dt> 
<dd>Perform various QC operations to clean a GFF or GTF file.</dd> 
<dt>search</dt> 
<dd>Search the attributes.</dd> 
<dt>sanitize</dt> 
<dd>Sanitize a GFF file. Might get merged with clean feature later. Cleans and adds useful annotations to a GFF file: - Ensures that start &gt; end in all entries - Adds an entry id (eid) to each entry to make files grep-able Outputs result to stdout unless asked to sanitize in place.</dd> 
<dt>rmdups</dt> 
<dd>Remove duplicates from a GFF file.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
