---
title: "apop_db_to_crosstab(1)"
name: "apop_db_to_crosstab"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apop_db_to_crosstab/"
description: "apop_db_to_crosstab – command line utility to convert a three-column table to a crosstab"
---

<p>apop_db_to_crosstab – command line utility to convert a three-column table to a crosstab</p> <h2>SYNOPSIS</h2>
<pre><code>apop_db_to_crosstab [opts] dbname table_name rows columns data</code></pre><h2>DESCRIPTION</h2>
<p>A command-line wrapper for the apop_db_to_crosstab function. See Apophenia's online documentation for that function for details and tricks. The default for the data column is a count [count(*)] The column is optional; leave it out if you want a single-dimensional crosstab. If you need a non-default data column but want a 1-D crosstab, use 1 as your column.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>delimiter (default: &lt;tab&gt;)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose: prints status info on stderr</dd> 
<dt><b>-v</b> <b>-v</b></dt> 
<dd>very verbose: also print queries executed on stderr</dd> 
<dt><b>-h</b></dt> 
<dd>display this help and exit</dd>
</dl>
