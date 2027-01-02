---
title: "datalad-export-archive-ora(1)"
name: "datalad-export-archive-ora"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-export-archive-ora/"
description: "datalad export-archive-ora – export an archive of a local annex object store for the ORA remote."
---

<p><b>datalad export-archive-ora</b> - export an archive of a local annex object store for the ORA remote.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad export-archive-ora [-h] [-d DATASET] [--for LABEL] [--annex-wanted FILTERS] [--from FROM [FROM ...]] [--missing-content {error|continue|ignore}] [--version] TARGET ...</code></pre><h2>DESCRIPTION</h2>
<p>Keys in the local annex object store are reorganized in a temporary directory (using links to avoid storage duplication) to use the the directory-type special remote. This alternative object store is then moved into a 7zip archive that is suitable for use in a ORA remote dataset store. Placing such an archive into::</p>
<p>&lt;dataset location&gt;/archives/archive.7z</p>
<p>Enables the ORA special remote to locate and retrieve all keys contained in the archive.</p> <h2>OPTIONS</h2>
<dl> 
<dt>TARGET</dt> 
<dd>if an existing directory, an 'archive.7z' is placed into it, otherwise this is the path to the target archive. Constraints: value must be a string or value must be NONE</dd> 
<dt>list of options for 7z to replace the default '-mx0' to generate an uncompressed archive.</dt> 
 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to process. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--for</b> LABEL</dt> 
<dd>name of the target sibling, wanted/preferred settings will be used to filter the files added to the archives. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--annex-wanted</b> FILTERS</dt> 
<dd>git-annex-preferred-content expression for git-annex find to filter files. Should start with 'or' or 'and' when used in combination with `--for`.</dd> 
<dt><b>--from</b> FROM [FROM ...]</dt> 
<dd>one or multiple tree-ish from which to select files.</dd> 
<dt><b>--missing-content</b> {error|continue|ignore}</dt> 
<dd>By default, any discovered file with missing content will result in an error and the export is aborted. Setting this to 'continue' will issue warnings instead of failing on error. The value 'ignore' will only inform about problem at the 'debug' log level. The latter two can be helpful when generating a TAR archive from a dataset where some file content is not available locally. Constraints: value must be one of ('error', 'continue', 'ignore') [Default: 'error']</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
