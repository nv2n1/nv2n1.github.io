---
title: "datalad-unlock(1)"
name: "datalad-unlock"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-unlock/"
description: "datalad unlock – unlock file(s) of a dataset"
---

<p><b>datalad unlock</b> - unlock file(s) of a dataset</p> <h2>SYNOPSIS</h2>
<pre><code>datalad unlock [-h] [-d DATASET] [-r] [-R LEVELS] [--version] [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Unlock files of a dataset in order to be able to edit the actual content</p> <h3>Examples</h3>
<p>Unlock a single file::</p>
<p> <br/> % datalad unlock &lt;path/to/file&gt;</p>
<p>Unlock all contents in the dataset::</p>
<p> <br/> % datalad unlock .</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>path</dt> 
<dd>file(s) to unlock. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to unlock files in. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
