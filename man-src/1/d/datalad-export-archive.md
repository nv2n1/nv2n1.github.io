---
title: "datalad-export-archive(1)"
name: "datalad-export-archive"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-export-archive/"
description: "datalad export-archive – export the content of a dataset as a TAR/ZIP archive."
---

<p><b>datalad export-archive</b> - export the content of a dataset as a TAR/ZIP archive.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad export-archive [-h] [-d DATASET] [-t {tar|zip}] [-c {gz|bz2|}] [--missing-content {error|continue|ignore}] [--version] [PATH]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>File name of the generated TAR archive. If no file name is given the archive will be generated in the current directory and will be named: datalad_&lt;dataset_uuid&gt;.(tar.*|zip). To generate that file in a different directory, provide an existing directory as the file name. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to export. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-t</b> {tar|zip}, <b>--archivetype</b> {tar|zip}</dt> 
<dd>Type of archive to generate. Constraints: value must be one of ('tar', 'zip') [Default: 'tar']</dd> 
<dt><b>-c</b> {gz|bz2|}, <b>--compression</b> {gz|bz2|}</dt> 
<dd>Compression method to use. 'bz2' is not supported for ZIP archives. No compression is used when an empty string is given. Constraints: value must be one of ('gz', 'bz2', '') [Default: 'gz']</dd> 
<dt><b>--missing-content</b> {error|continue|ignore}</dt> 
<dd>By default, any discovered file with missing content will result in an error and the export is aborted. Setting this to 'continue' will issue warnings instead of failing on error. The value 'ignore' will only inform about problem at the 'debug' log level. The latter two can be helpful when generating a TAR archive from a dataset where some file content is not available locally. Constraints: value must be one of ('error', 'continue', 'ignore') [Default: 'error']</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
