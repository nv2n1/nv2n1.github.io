---
title: "tdbc_tokenize(3)"
name: "tdbc_tokenize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdbc_tokenize/"
description: "tdbc::tokenize – TDBC SQL tokenizer"
---

<p>tdbc::tokenize – TDBC SQL tokenizer</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdbc 1.0
tdbc::tokenize string
</code></pre><h2>DESCRIPTION</h2>
<p>As a convenience to database drivers, Tcl Database Connectivity (TDBC) provides a command to break SQL code apart into tokens so that bound variables can readily be identified and substituted.</p>
<p>The <b>tdbc::tokenize</b> command accepts as its parameter a string that is expected to contain one or more SQL statements. It returns a list of substrings; concatenating these substrings together will yield the original string. Each substring is one of the following:</p>
<dl> 
<dt>[1]</dt> 
<dd>A bound variable, which begins with one of the characters '<b>:</b>', '<b>@</b>', or '<b>$</b>'. The remainder of the string is the variable name and will consist of alphanumeric characters and underscores. (The leading character will be be non-numeric.)</dd> 
<dt>[2]</dt> 
<dd>A semicolon that separates two SQL statements.</dd> 
<dt>[3]</dt> 
<dd>Something else in a SQL statement. The tokenizer does not attempt to parse SQL; it merely identifies bound variables (distinguishing them from similar strings appearing inside quotes or comments) and statement delimiters.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tdbc(3tcl), tdbc::connection(3tcl), tdbc::statement(3tcl), tdbc::resultset(3tcl)</p> <h2>KEYWORDS</h2>
<p>TDBC, SQL, database, tokenize</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 by Kevin B. Kenny.</p>
