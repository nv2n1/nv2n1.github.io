---
title: "datalad-no-annex(1)"
name: "datalad-no-annex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-no-annex/"
description: "datalad no-annex – configure a dataset to never put some content into the dataset's annex"
---

<p><b>datalad no-annex</b> - configure a dataset to never put some content into the dataset's annex</p> <h2>SYNOPSIS</h2>
<pre><code>datalad no-annex [-h] [-d DATASET] [--pattern PATTERN [PATTERN ...]] [--ref-dir REF_DIR] [--makedirs] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>This can be useful in mixed datasets that also contain textual data, such as source code, which can be efficiently and more conveniently managed directly in Git.</p>
<p>Patterns generally look like this::</p>
<p>code/*</p>
<p>which would match all file in the code directory. In order to match all files under ``code/``, including all its subdirectories use such a pattern::</p>
<p>code/**</p>
<p>Note that this command works incrementally, hence any existing configuration (e.g. from a previous plugin run) is amended, not replaced.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to configure. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--pattern</b> <i>PATTERN</i> [<i>PATTERN</i> ...]</dt> 
<dd>list of path patterns. Any content whose path is matching any pattern will not be annexed when added to a dataset, but instead will be tracked directly in Git. Path pattern have to be relative to the directory given by the REF_DIR option. By default, patterns should be relative to the root of the dataset.</dd> 
<dt><b>--ref-dir</b> <i>REF_DIR</i></dt> 
<dd>Relative path (within the dataset) to the directory that is to be configured. All patterns are interpreted relative to this path, and configuration is written to a ``.gitattributes`` file in this directory. [Default: '.']</dd> 
<dt><b>--makedirs</b></dt> 
<dd>If set, any missing directories will be created in order to be able to place a file into ``--ref-dir``.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
