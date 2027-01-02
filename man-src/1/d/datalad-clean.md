---
title: "datalad-clean(1)"
name: "datalad-clean"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-clean/"
description: "datalad clean – clean up after DataLad (possible temporary files etc.)"
---

<p><b>datalad clean</b> - clean up after DataLad (possible temporary files etc.)</p> <h2>SYNOPSIS</h2>
<pre><code>datalad clean [-h] [-d DATASET] [--what [WHAT ...]] [--dry-run] [-r] [-R LEVELS] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>Removes temporary files and directories left behind by DataLad and git-annex in a dataset.</p> <h3>Examples</h3>
<p>Clean all known temporary locations of a dataset::</p>
<p> <br/> % datalad clean</p>
<p>Report on all existing temporary locations of a dataset::</p>
<p> <br/> % datalad clean --dry-run</p>
<p>Clean all known temporary locations of a dataset and all its subdatasets::</p>
<p> <br/> % datalad clean -r</p>
<p>Clean only the archive extraction caches of a dataset and all its subdatasets::</p>
<p> <br/> % datalad clean --what cached-archives -r</p>
<p>Report on existing annex transfer files of a dataset and all its subdatasets::</p>
<p> <br/> % datalad clean --what annex-transfer -r --dry-run</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to perform the clean operation on. If no dataset is given, an attempt is made to identify the dataset in current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--what</b> [<i>WHAT</i> ...]</dt> 
<dd>What to clean. If none specified -- all known targets are considered. Constraints: value must be one of ('cached-archives', 'annex-tmp', 'annex-transfer', 'search-index') or value must be NONE</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Report on cleanable locations - not actually cleaning up anything.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
