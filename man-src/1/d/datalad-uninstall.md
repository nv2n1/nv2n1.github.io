---
title: "datalad-uninstall(1)"
name: "datalad-uninstall"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-uninstall/"
description: "datalad uninstall – dEPRECATED: use the DROP command"
---

<p><b>datalad uninstall</b> - dEPRECATED: use the DROP command</p> <h2>SYNOPSIS</h2>
<pre><code>datalad uninstall [-h] [-d DATASET] [-r] [--nocheck] [--if-dirty {fail,save-before,ignore}] [--version] [PATH ...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path/name of the component to be uninstalled. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> DATASET, <b>--dataset</b> DATASET</dt> 
<dd>specify the dataset to perform the operation on. If no dataset is given, an attempt is made to identify a dataset based on the PATH given. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>--nocheck</b></dt> 
<dd>whether to perform checks to assure the configured minimum number (remote) source for data. Give this option to skip checks.</dd> 
<dt><b>--if-dirty</b> {fail, save-before, ignore}</dt> 
<dd>desired behavior if a dataset with unsaved changes is discovered: 'fail' will trigger an error and further processing is aborted; 'save-before' will save all changes prior any further action; 'ignore' let's datalad proceed as if the dataset would not have unsaved changes. [Default: 'save-before']</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
