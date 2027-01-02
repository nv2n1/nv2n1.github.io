---
title: "gffutils-cli-children(1)"
name: "gffutils-cli-children"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gffutils-cli-children/"
description: "gffutils-cli_children – Fetch children from the database according to ID"
---

<p>gffutils-cli_children – Fetch children from the database according to ID</p> <h2>DESCRIPTION</h2>
<p>usage: gffutils-cli children [-h] [-l LIMIT] [--exclude EXCLUDE]</p>
<dl> 
<dt>[--exclude-self]</dt> 
<dd>db [ids]</dd>
</dl>
<p>Fetch children from the database according to ID.</p> <h3>positional arguments:</h3>
<dl> 
<dt>db</dt> 
<dd>Database to use. If a GFF or GTF file is provided instead for this argument, a database will be created for you. This can take some time (several minutes), so it's best to create one ahead of time.</dd> 
<dt>ids</dt> 
<dd>Comma-separated list of IDs. These IDs, along with their children, will be returned (subject to <b>--limit</b> and <b>--exclude</b>). If none provided, use all genes in the database (default: -)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b>, <b>--limit</b> LIMIT</dt> 
<dd>Feature type (string), or level (integer). No children below this level will be returned (default: -)</dd> 
<dt><b>--exclude</b> EXCLUDE</dt> 
<dd>Comma-separated list of featuretypes to filter out (like grep <b>-v</b>) (default: -)</dd> 
<dt><b>--exclude-self</b></dt> 
<dd>Use this to suppress reporting the IDs you've provided. (default: False)</dd>
</dl>
