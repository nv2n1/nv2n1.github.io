---
title: "datalad-download-url(1)"
name: "datalad-download-url"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-download-url/"
description: "datalad download-url – download content"
---

<p><b>datalad download-url</b> - download content</p> <h2>SYNOPSIS</h2>
<pre><code>datalad download-url [-h] [-d PATH] [-O PATH] [-o] [--archive] [--nosave] [-m MESSAGE] [--version] url [url ...]</code></pre><h2>DESCRIPTION</h2>
<p>It allows for a uniform download interface to various supported URL schemes (see command help for details), re-using or asking for authentication details maintained by datalad.</p> <h3>Examples</h3>
<p>Download files from an http and S3 URL::</p>
<p> <br/> % datalad download-url http://example.com/file.dat s3://bucket/file2.dat</p>
<p>Download a file to a path and provide a commit message::</p>
<p> <br/> % datalad download-url -m 'added a file' -O myfile.dat s3://bucket/file2.dat</p>
<p>Append a trailing slash to the target path to download into a specified directory::</p>
<p> <br/> % datalad download-url --path=data/ http://example.com/file.dat</p>
<p>Leave off the trailing slash to download into a regular file::</p>
<p> <br/> % datalad download-url --path=data http://example.com/file.dat</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>url</dt> 
<dd>URL(s) to be downloaded. Supported protocols: 'ftp', 'http', 'https', 's3', 'shub'. Constraints: value must be a string  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> PATH, <b>--dataset</b> PATH</dt> 
<dd>specify the dataset to add files to. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Use --nosave to prevent adding files to the dataset. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-O</b> <i>PATH</i>, <b>--path</b> <i>PATH</i></dt> 
<dd>target for download. If the path has a trailing separator, it is treated as a directory, and each specified URL is downloaded under that directory to a base name taken from the URL. Without a trailing separator, the value specifies the name of the downloaded file (file name extensions inferred from the URL may be added to it, if they are not yet present) and only a single URL should be given. In both cases, leading directories will be created if needed. This argument defaults to the current directory. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-o</b>, <b>--overwrite</b></dt> 
<dd>flag to overwrite it if target file exists.</dd> 
<dt><b>--archive</b></dt> 
<dd>pass the downloaded files to datalad add-archive-content --delete.</dd> 
<dt><b>--nosave</b></dt> 
<dd>by default all modifications to a dataset are immediately saved. Giving this option will disable this behavior.</dd> 
<dt><b>-m</b> MESSAGE, <b>--message</b> MESSAGE</dt> 
<dd>a description of the state or the changes made to a dataset. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
