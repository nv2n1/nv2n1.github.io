---
title: "apop_text_to_db(1)"
name: "apop_text_to_db"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apop_text_to_db/"
description: "apop_text_to_db – command line utility to convert a text file into a database table"
---

<p>apop_text_to_db – command line utility to convert a text file into a database table</p> <h2>SYNOPSIS</h2>
<pre><code>apop_text_to_db [-d delimiters] text_file table_name dbname</code></pre><h2>DESCRIPTION</h2>
<p>If the input text file name is a single dash, -, then read from STDIN. Input must be plain ASCII or UTF-8.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>the single-character delimiters to use, e.g., <b>-d</b> &quot; ,&quot; or <b>-d</b> &quot;\t&quot; (which you will almost certainly have to write as <b>-d</b> &quot;\\t&quot;) (default: &quot;|,\t&quot;, meaning that any of a pipe, comma, or tab will delimit separate entries)</dd> 
<dt><b>-nc</b></dt> 
<dd>data does not include column names</dd> 
<dt><b>-n</b> regex</dt> 
<dd>case-insensitive regular expression indicating Null values (default: NaN)</dd> 
<dt><b>-m</b></dt> 
<dd>use a MySQL database (default: SQLite)</dd> 
<dt><b>-f</b></dt> 
<dd>fixed width field ends: <b>-f</b>&quot;3,8,12,17&quot; (first char is one, not zero)</dd> 
<dt><b>-u</b></dt> 
<dd>mysql username</dd> 
<dt><b>-p</b></dt> 
<dd>mysql password</dd> 
<dt><b>-r</b></dt> 
<dd>data includes row names</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity</dd> 
<dt><b>-N</b></dt> 
<dd>a comma-separated list of column names: <b>-N</b>&quot;apple,banana,carrot,durian&quot;</dd> 
<dt><b>-en</b></dt> 
<dd>if table exists, do nothing and exit</dd> 
<dt><b>-ed</b></dt> 
<dd>if table exists, retain the table, delete all data, refill with the new data (i.e., call 'delete * from your_table')</dd> 
<dt><b>-eo</b></dt> 
<dd>if table exists, overwrite the table from scratch (deleting the previous table entirely)</dd> 
<dt><b>-ea</b></dt> 
<dd>if table exists, append new data to the existing table</dd> 
<dt><b>-h</b></dt> 
<dd>display this help and exit</dd>
</dl>
