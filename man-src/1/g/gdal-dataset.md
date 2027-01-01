---
title: "gdal-dataset(1)"
name: "gdal-dataset"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-dataset/"
description: "gdal-dataset – Entry point for dataset management commands"
---

<p>gdal-dataset – Entry point for dataset management commands</p>
<p>Added in version 3.12.</p>

<p><b>gdal dataset</b> can perform various operations on data files, depending on the chosen operation. This includes identifying data types and deleting, renaming or copying the files.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal dataset &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - check:    Check whether there are errors when reading the content of a dataset.
  - copy:     Copy files of a dataset. (alias: cp)
  - delete:   Delete dataset(s). (alias: rm, remove)
  - identify: Identify driver opening dataset(s).
  - rename:   Rename files of a dataset. (alias: ren, mv)
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]</code></pre><h2>AVAILABLE SUB-COMMANDS</h2> <ul> <li><i>gdal dataset identify</i>: Identify driver opening dataset(s)</li> <li><i>gdal dataset check</i>: Check whether there are errors when reading the content of a dataset.</li> <li><i>gdal dataset copy</i>: Copy files of a dataset.</li> <li><i>gdal dataset rename</i>: Rename files of a dataset.</li> <li><i>gdal dataset delete</i>: Delete dataset(s)</li>
</ul><h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
