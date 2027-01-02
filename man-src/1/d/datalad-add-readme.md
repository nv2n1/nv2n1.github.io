---
title: "datalad-add-readme(1)"
name: "datalad-add-readme"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-add-readme/"
description: "datalad add-readme – add basic information about DataLad datasets to a README file"
---

<p><b>datalad add-readme</b> - add basic information about DataLad datasets to a README file</p> <h2>SYNOPSIS</h2>
<pre><code>datalad add-readme [-h] [-d DATASET] [--existing {skip|append|replace}] [--version] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>The README file is added to the dataset and the addition is saved in the dataset. Note: Make sure that no unsaved modifications to your dataset's</p> <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>Path of the README file within the dataset. Constraints: value must be a string [Default: 'README.md']  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>Dataset to add information to. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--existing</b> {skip|append|replace}</dt> 
<dd>How to react if a file with the target name already exists: 'skip': do nothing; 'append': append information to the existing file; 'replace': replace the existing file with new content. Constraints: value must be one of ('skip', 'append', 'replace') [Default: 'skip']</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
