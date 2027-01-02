---
title: "ParseDb.py(1)"
name: "parsedb-py"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsedb-py/"
description: "ParseDb.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>ParseDb.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p>usage: ParseDb.py [--version] [-h] ...</p>
<p>Parses tab delimited database files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Database operation</dd>
</dl>
<dl> 
<dt>add</dt> 
<dd>Adds field and value pairs.</dd> 
<dt>delete</dt> 
<dd>Deletes specific records.</dd> 
<dt>drop</dt> 
<dd>Deletes entire fields.</dd> 
<dt>index</dt> 
<dd>Adds a numeric index field.</dd> 
<dt>rename</dt> 
<dd>Renames fields.</dd> 
<dt>select</dt> 
<dd>Selects specific records.</dd> 
<dt>sort</dt> 
<dd>Sorts records by field values.</dd> 
<dt>update</dt> 
<dd>Updates field and value pairs.</dd> 
<dt>merge</dt> 
<dd>Merges files.</dd> 
<dt>split</dt> 
<dd>Splits database files by field values.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>sequences</dd> 
 
<dd>FASTA formatted sequences output from the subcommands fasta and clip.</dd> 
 
<dd>&lt;field&gt;-&lt;value&gt;</dd> 
 
<dd>database files partitioned by annotation &lt;field&gt; and &lt;value&gt;.</dd> 
 
<dd>parse-&lt;command&gt;</dd> 
 
<dd>output of the database modification functions where &lt;command&gt; is one of the subcommands add, index, drop, delete, rename, select, sort or update.</dd>
</dl> <h3>required fields:</h3>
<dl> 
 
<dd>sequence_id</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
