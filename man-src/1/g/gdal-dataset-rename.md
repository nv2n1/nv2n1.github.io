---
title: "gdal-dataset-rename(1)"
name: "gdal-dataset-rename"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-dataset-rename/"
description: "gdal-dataset-rename – Rename files of a dataset"
---

<p>gdal-dataset-rename – Rename files of a dataset</p>
<p>Added in version 3.12.</p>

<p><b>gdal dataset rename</b> rename the dataset file(s), including potential side-car/associated files.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal dataset rename [OPTIONS] &lt;SOURCE&gt; &lt;DESTINATION&gt;
Rename files of a dataset.
Positional arguments:
  --source &lt;SOURCE&gt;            Source dataset name [required]
  --destination &lt;DESTINATION&gt;  Destination dataset name [required]
Common Options:
  -h, --help                   Display help message and exit
  --json-usage                 Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;       Configuration option [may be repeated]
Options:
  --overwrite                  Whether overwriting existing output dataset is allowed
Advanced Options:
  -f, --format &lt;FORMAT&gt;        Dataset format</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>--source &lt;FILENAME&gt;</b></dt> 
<dd>Source file name or directory name. Required.</dd>
</dl><dl> 
<dt><b>--destination &lt;FILENAME&gt;</b></dt> 
<dd>Destination file name or directory name. Required.</dd>
</dl><dl> 
<dt><b>-f, ---format &lt;FORMAT&gt;</b></dt> 
<dd>Dataset format. Overrides the automatic format detection.</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Rename a dataset</h3> 
<pre>$ gdal dataset rename old_name.tif new_name.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
