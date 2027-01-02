---
title: "readstat(1)"
name: "readstat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readstat/"
description: "readstat – read and write data set files from SAS, SPSS, and Stata"
---

<p>readstat – read and write data set files from SAS, SPSS, and Stata</p> <h2>SYNOPSIS</h2>
<p>readstat input-file</p><p>readstat [-f] input-file output-file</p><p>readstat [-f] input-file metadata-file output-file</p><h2>DESCRIPTION</h2>
<p><b>readstat</b> converts data set files from popular statistics packages stored in both plain-text and binary formats.</p>
<p>In the first invocation style, <b>readstat</b> displays metadata from <i>input-file</i>, including the row count, column count, text encoding, and timestamp. <i>input-file</i> should be a file with one of the following extensions:</p>
<dl> 
<dt><i>sas7bdat</i></dt> 
<dd>SAS binary file, created with SAS version 7 or newer</dd> 
<dt><i>xpt</i></dt> 
<dd>SAS portable file, version 5 or version 8, created with the SAS XPORT command</dd> 
<dt><i>sav</i></dt> 
<dd>SPSS uncompressed binary file</dd> 
<dt><i>zsav</i></dt> 
<dd>SPSS compressed binary file</dd> 
<dt><i>por</i></dt> 
<dd>SPSS portable file</dd> 
<dt><i>dta</i></dt> 
<dd>Stata binary file, version 104 or newer</dd>
</dl>
<p>If the row count cannot be determined from the file header, which is sometimes the case with SPSS binary files and always the case with SPSS portable files, <b>readstat</b> will report a value of -1.</p>
<p>In the second invocation style, <b>readstat</b> converts <i>input-file</i> to <i>output-file</i>, e.g. a SAS portable file to a Stata binary file. In addition to the preceding extension list, <i>output-file</i> may have extension <i>csv</i> or <i>xlsx</i>, which creates a CSV or Excel file, respectively.</p>
<p>The third invocation style is used when additional metadata about the input file, such as value labels or column widths, is stored in a separate file. Several types of metadata file are supported:</p>
<dl> 
<dt><i>sas7bcat</i></dt> 
<dd>SAS binary &quot;catalog&quot; file, created with SAS version 7 or newer, containing value labels</dd> 
<dt><i>json</i></dt> 
<dd>JavaScript Object Notation (JSON) file, containing column metadata that cannot be gleaned from the input CSV. For details, see the manual page for the <b>extract_metadata</b> command.</dd> 
<dt><i>dct</i></dt> 
<dd>Stata dictionary file, containing the data layout and column metadata for a plain-text input file.</dd> 
<dt><i>sps</i></dt> 
<dd>SPSS command file, describing the data layout and column metadata for a plain-text input file.</dd> 
<dt><i>sps</i></dt> 
<dd>SAS command file, describing the data layout and column metadata for a plain-text input file.</dd>
</dl>
<p>The last three formats can be used for both fixed-width and delimiter-separated (e.g. tab-separated) input files. These are commonly distributed along with plain-text ASCII data sets.</p>
<p>Both input and output formats are implied by the file extension.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Overwrite any existing <i>output-file</i>.</dd>
</dl> <h2>BUGS</h2>
<p>SAS binary files created by <b>readstat</b> do not open with current versions of SAS.</p>
<p>The finer details of format strings (e.g. &quot;%8.2g&quot;) are not properly converted between file formats.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2012-2019 Evan Miller, and others where indicated.</p>
