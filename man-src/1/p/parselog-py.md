---
title: "ParseLog.py(1)"
name: "parselog-py"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parselog-py/"
description: "ParseLog.py – Parses records in the console log of pRESTO modules"
---

<p>ParseLog.py – Parses records in the console log of pRESTO modules</p> <h2>DESCRIPTION</h2>
<p>usage: ParseLog.py [--version] [-h] [-o OUT_FILES [OUT_FILES ...]]</p>
<dl> 
 
<dd>[--outdir OUT_DIR] [--outname OUT_NAME] [--delim DELIMITER DELIMITER DELIMITER] <b>-l</b> RECORD_FILES [RECORD_FILES ...] <b>-f</b> FIELDS [FIELDS ...]</dd>
</dl>
<p>Parses records in the console log of pRESTO modules</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>standard arguments:</h3>
<dl> 
<dt><b>-o</b> OUT_FILES [OUT_FILES ...]</dt> 
<dd>Explicit output file name(s). Note, this argument cannot be used with the <b>--failed</b>, <b>--outdir</b>, or <b>--outname</b> arguments. If unspecified, then the output filename will be based on the input filename(s). (default: None)</dd> 
<dt><b>--outdir</b> OUT_DIR</dt> 
<dd>Specify to changes the output directory to the location specified. The input file directory is used if this is not specified. (default: None)</dd> 
<dt><b>--outname</b> OUT_NAME</dt> 
<dd>Changes the prefix of the successfully processed output file to the string specified. May not be specified with multiple input files. (default: None)</dd> 
<dt><b>--delim</b> DELIMITER DELIMITER DELIMITER</dt> 
<dd>A list of the three delimiters that separate annotation blocks, field names and values, and values within a field, respectively. (default: ('|', '=', ','))</dd>
</dl> <h3>parsing arguments:</h3>
<dl> 
<dt><b>-l</b> RECORD_FILES [RECORD_FILES ...]</dt> 
<dd>List of log files to parse. (default: None)</dd> 
<dt><b>-f</b> FIELDS [FIELDS ...]</dt> 
<dd>List of fields to collect. The sequence identifier may be specified using the hidden field name &quot;ID&quot;. (default: None)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>table</dd> 
 
<dd>tab delimited table of the selected annotations.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>&lt;user defined&gt;</dd> 
 
<dd>annotation fields specified by the <b>-f</b> argument.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
