---
title: "UnifyHeaders.py(1)"
name: "unifyheaders-py"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unifyheaders-py/"
description: "UnifyHeaders.py – Unifies annotation fields based on grouping scheme"
---

<p>UnifyHeaders.py – Unifies annotation fields based on grouping scheme</p> <h2>DESCRIPTION</h2>
<p>usage: UnifyHeaders.py [--version] [-h] ...</p>
<p>Unifies annotation fields based on grouping scheme</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Annotation operation</dd> 
 
<dd>consensus</dd> 
 
<dd>Reassign fields to consensus values.</dd>
</dl>
<dl> 
<dt>delete</dt> 
<dd>Delete sequences with differing field values.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>unify-pass</dd> 
 
<dd>Reads passing annotation filtering or consensus.</dd> 
 
<dd>unify-fail</dd> 
 
<dd>Reading failing filtering.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>&lt;user defined&gt;</dd> 
 
<dd>annotation fields specified by the <b>-f</b> and <b>-k</b> arguments.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
