---
title: "extract_metadata(1)"
name: "extract_metadata"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extract_metadata/"
description: "extract_metadata – read column metadata from SPSS and Stata binary files, and format it as JSON"
---

<p>extract_metadata – read column metadata from SPSS and Stata binary files, and format it as JSON</p> <h2>SYNOPSIS</h2>
<pre><code>extract_metadata input-file output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>extract_metadata</b> reads column metadata from existing binary data files, so that <b>readstat</b> can produce new, column-compatible binary files from CSV input files. Both programs use JSON as a metadata interchange format.</p>
<p>The <i>input-file</i> should be a file with one of the following extensions:</p>
<dl> 
<dt><i>dta</i></dt> 
<dd>Stata binary file, version 104 or newer</dd> 
<dt><i>sav</i></dt> 
<dd>SPSS uncompressed binary file</dd> 
<dt><i>zsav</i></dt> 
<dd>SPSS compressed binary file</dd>
</dl>
<p>In all cases, <i>output-file</i> should end in .json.</p> <h2>EXAMPLE</h2>
<p>Suppose you have a Stata file with last year's survey data, and want to produce a compatible Stata file containing this year's survey data. First, extract the metadata:</p>
 <pre>extract_metadata last-year.dta survey-metadata.json</pre> 
<p>Now apply it to this year's data, which is stored in a CSV file:</p>
 <pre>readstat this-year.csv metadata.json this-year.dta</pre> 
<p>The first line of the CSV file should contain column names which match the column names in last-year.dta. If everything went well, your new binary data set is now stored in this-year.dta.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2012-2019 Evan Miller, and others where indicated.</p>
