---
title: "datalad-copy-file(1)"
name: "datalad-copy-file"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-copy-file/"
description: "datalad copy-file – copy files and their availability metadata from one dataset to another."
---

<p><b>datalad copy-file</b> - copy files and their availability metadata from one dataset to another.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad copy-file [-h] [-d DATASET] [--recursive] [--target-dir DIRECTORY] [--specs-from SOURCE] [-m MESSAGE] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>The difference to a system copy command is that here additional content availability information, such as registered URLs, is also copied to the target dataset. Moreover, potentially required git-annex special remote configurations are detected in a source dataset and are applied to a target dataset in an analogous fashion. It is possible to copy a file for which no content is available locally, by just copying the required metadata on content identity and availability.</p>
<dl> 
<dt>NOTE</dt> 
<dd>At the moment, only URLs for the special remotes 'web' (git-annex built-in) and 'datalad' are recognized and transferred.</dd>
</dl>
<p>The interface is modeled after the POSIX 'cp' command, but with one additional way to specify what to copy where: --specs-from allows the caller to flexibly input source-destination path pairs.</p>
<p>This command can copy files out of and into a hierarchy of nested datasets. Unlike with other DataLad command, the --recursive switch does not enable recursion into subdatasets, but is analogous to the POSIX 'cp' command switch and enables subdirectory recursion, regardless of dataset boundaries. It is not necessary to enable recursion in order to save changes made to nested target subdatasets.</p> <h3>Examples</h3>
<p>Copy a file into a dataset 'myds' using a path and a target directory specification, and save its addition to 'myds'::</p>
<p> <br/> % datalad copy-file path/to/myfile -d path/to/myds</p>
<p>Copy a file to a dataset 'myds' and save it under a new name by providing two paths::</p>
<p> <br/> % datalad copy-file path/to/myfile path/to/myds/new -d path/to/myds</p>
<p>Copy a file into a dataset without saving it::</p>
<p> <br/> % datalad copy-file path/to/myfile -t path/to/myds</p>
<p>Copy a directory and its subdirectories into a dataset 'myds' and save the addition in 'myds'::</p>
<p> <br/> % datalad copy-file path/to/dir -r -d path/to/myds</p>
<p>Copy files using a path and optionally target specification from a file::</p>
<p> <br/> % datalad copy-file -d path/to/myds --specs-from specfile</p>
<p>Read a specification from stdin and pipe the output of a find command into the copy-file command::</p>
<p> <br/> % find &lt;expr&gt; | datalad copy-file -d path/to/myds --specs-from -</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>paths to copy (and possibly a target path to copy to). Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>root dataset to save after copy operations are completed. All destination paths must be within this dataset, or its subdatasets. If no dataset is given, dataset modifications will be left unsaved. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--recursive</b>, <b>-r</b></dt> 
<dd>copy directories recursively.</dd> 
<dt><b>--target-dir</b> DIRECTORY, <b>-t</b> DIRECTORY</dt> 
<dd>copy all source files into this DIRECTORY. This value is overridden by any explicit destination path provided via --specs-from. When not given, this defaults to the path of the dataset specified via --dataset. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--specs-from</b> SOURCE</dt> 
<dd>read list of source (and destination) path names from a given file, or stdin (with '-'). Each line defines either a source path, or a source/destination path pair (separated by a null byte character).</dd> 
<dt><b>-m</b> MESSAGE, <b>--message</b> MESSAGE</dt> 
<dd>a description of the state or the changes made to a dataset. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
