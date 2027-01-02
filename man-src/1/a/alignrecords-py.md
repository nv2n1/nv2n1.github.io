---
title: "AlignRecords.py(1)"
name: "alignrecords-py"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignrecords-py/"
description: "AlignRecords.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>AlignRecords.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p>usage: AlignRecords.py [--version] [-h] ...</p>
<p>Multiple aligns sequence fields</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>alignment method</dd>
</dl>
<dl> 
<dt>across</dt> 
<dd>Multiple aligns sequence columns within groups and across rows using MUSCLE.</dd> 
<dt>within</dt> 
<dd>Multiple aligns sequence fields within rows using MUSCLE</dd> 
<dt>block</dt> 
<dd>Multiple aligns sequence groups across both columns and rows using MUSCLE.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>align-pass</dd> 
 
<dd>database with multiple aligned sequences.</dd> 
 
<dd>align-fail</dd> 
 
<dd>database with records failing alignment.</dd>
</dl> <h3>required fields:</h3>
<dl> 
 
<dd>sequence_id, v_call, j_call &lt;field&gt;</dd> 
 
<dd>user specified sequence fields to align.</dd>
</dl> <h3>output fields:</h3>
<dl> 
 
<dd>&lt;field&gt;_align</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
