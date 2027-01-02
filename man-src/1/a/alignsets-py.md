---
title: "AlignSets.py(1)"
name: "alignsets-py"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignsets-py/"
description: "AlignSets.py – Multiple aligns input sequences by group"
---

<p>AlignSets.py – Multiple aligns input sequences by group</p> <h2>DESCRIPTION</h2>
<p>usage: AlignSets.py [--version] [-h] ...</p>
<p>Multiple aligns input sequences by group</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Alignment method</dd>
</dl>
<dl> 
<dt>muscle</dt> 
<dd>Align sequence sets using muscle.</dd> 
<dt>offset</dt> 
<dd>Align sequence sets using predefined 5' offset.</dd> 
<dt>table</dt> 
<dd>Create a 5' offset table by primer multiple alignment.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>align-pass</dd> 
 
<dd>multiple aligned reads.</dd> 
 
<dd>align-fail</dd> 
 
<dd>raw reads failing multiple alignment.</dd> 
 
<dd>offsets-forward</dd> 
 
<dd>5' offset table for input into offset subcommand.</dd> 
 
<dd>offsets-reverse</dd> 
 
<dd>3' offset table for input into offset subcommand.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>None</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
