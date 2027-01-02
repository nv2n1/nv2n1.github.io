---
title: "datalad-export-to-figshare(1)"
name: "datalad-export-to-figshare"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-export-to-figshare/"
description: "datalad export-to-figshare – export the content of a dataset as a ZIP archive to figshare"
---

<p><b>datalad export-to-figshare</b> - export the content of a dataset as a ZIP archive to figshare</p> <h2>SYNOPSIS</h2>
<pre><code>datalad export-to-figshare [-h] [-d DATASET] [--missing-content {error|continue|ignore}] [--no-annex] [--article-id ID] [--version] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>Very quick and dirty approach. Ideally figshare should be supported as a proper git annex special remote. Unfortunately, figshare does not support having directories, and can store only a flat list of files. That makes it impossible for any sensible publishing of complete datasets.</p>
<p>The only workaround is to publish dataset as a zip-ball, where the entire content is wrapped into a .zip archive for which figshare would provide a navigator.</p> <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>File name of the generated ZIP archive. If no file name is given the archive will be generated in the top directory of the dataset and will be named: datalad_&lt;dataset_uuid&gt;.zip. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to export. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--missing-content</b> {error|continue|ignore}</dt> 
<dd>By default, any discovered file with missing content will result in an error and the plugin is aborted. Setting this to 'continue' will issue warnings instead of failing on error. The value 'ignore' will only inform about problem at the 'debug' log level. The latter two can be helpful when generating a TAR archive from a dataset where some file content is not available locally. Constraints: value must be one of ('error', 'continue', 'ignore') [Default: 'error']</dd> 
<dt><b>--no-annex</b></dt> 
<dd>By default the generated .zip file would be added to annex, and all files would get registered in git-annex to be available from such a tarball. Also upon upload we will register for that archive to be a possible source for it in annex. Setting this flag disables this behavior.</dd> 
<dt><b>--article-id</b> ID</dt> 
<dd>Which article to publish to. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
