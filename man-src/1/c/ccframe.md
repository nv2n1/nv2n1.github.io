---
title: "ccframe(1)"
name: "ccframe"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccframe/"
description: "ccframe – cclib script for writing data tables from computational chemistry files"
---

<p>ccframe – cclib script for writing data tables from computational chemistry files</p> <h2>DESCRIPTION</h2>
<p>usage: ccframe [-h] [-O OUTPUT] [--identifier IDENTIFIER] [-f]</p>
<dl> 
 
<dd>compchemlogfile [compchemlogfile ...]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>compchemlogfile</dt> 
<dd>one or more computational chemistry output files to parse and convert</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-O</b>, <b>--output</b> OUTPUT</dt> 
<dd>the output document to write, including an extension supported by pandas (csv, h5/hdf/hdf5, json, pickle/pkl, xlsx)</dd> 
<dt><b>--identifier</b> IDENTIFIER</dt> 
<dd>name of sheet which will contain DataFrame, if writing to an Excel file, or identifier for the group in HDFStore, if writing a HDF file</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite output file in case it already exists</dd>
</dl>
