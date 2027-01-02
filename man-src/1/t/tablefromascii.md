---
title: "tablefromascii(1)"
name: "tablefromascii"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tablefromascii/"
description: "tablefromascii – Convert an ASCII file to a table"
---

<p>tablefromascii – Convert an ASCII file to a table</p> <h2>SYNOPSIS</h2>
<pre><code>tablefromascii input [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts an ASCII table to a table. It can only handle scalar columns. The separator between the fields in the ASCII file can be specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-in</b> [string]</dt> 
<dd>Input ASCII file</dd> 
<dt><b>-out</b> [string]</dt> 
<dd>Output table name</dd> 
<dt><b>-headerfile</b> [string]</dt> 
<dd>Name of optional file containing headers</dd> 
<dt><b>-autoheader</b> [T|F]</dt> 
<dd>Determine header automatically? (default: F)</dd> 
<dt><b>-autoshape</b> [string]</dt> 
<dd>Shape if all columns are treated as one array</dd> 
<dt><b>-columnnames</b> [string]</dt> 
<dd>Comma separated names of the columns</dd> 
<dt><b>-datatypes</b> [string]</dt> 
<dd>Comma separated data types of the columns</dd> 
<dt><b>-sep</b> [string]</dt> 
<dd>One character separator between values</dd> 
<dt><b>-commentmarker</b> [string]</dt> 
<dd>Regex indicating comments</dd> 
<dt><b>-firstline</b> [int]</dt> 
<dd>First line to process (default: 1)</dd> 
<dt><b>-lastline</b> [int]</dt> 
<dd>Last line to process (&lt;0 is till end; default: -1)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ole Streicher with information from the source code.</p>
