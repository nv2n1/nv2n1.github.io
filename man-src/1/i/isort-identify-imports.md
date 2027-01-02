---
title: "isort-identify-imports(1)"
name: "isort-identify-imports"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isort-identify-imports/"
description: "isort-identify-imports – find Python import definitions"
---

<p>isort-identify-imports – find Python import definitions</p> <h2>DESCRIPTION</h2>
<p>usage: isort-identify-imports [-h] [--top-only] [--follow-links] [--unique |</p>
<dl> 
<dt><b>--packages</b> | <b>--modules</b> | <b>--attributes]</b></dt> 
<dd>files [files ...]</dd>
</dl>
<p>Get all import definitions from a given file. Use `-` as the first argument to represent stdin.</p> <h3>positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>One or more Python source files to search for imports.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--top-only</b></dt> 
<dd>Only identify imports that occur in before functions or classes.</dd> 
<dt><b>--unique</b></dt> 
<dd>If true, isort will only identify unique imports.</dd> 
<dt><b>--packages</b></dt> 
<dd>If true, isort will only identify the unique top level modules imported.</dd> 
<dt><b>--modules</b></dt> 
<dd>If true, isort will only identify the unique modules imported.</dd> 
<dt><b>--attributes</b></dt> 
<dd>If true, isort will only identify the unique attributes imported.</dd>
</dl> <h3>target options:</h3>
<dl> 
<dt><b>--follow-links</b></dt> 
<dd>Tells isort to follow symlinks that are encountered when running recursively.</dd>
</dl> <h2>SEE ALSO</h2>
<p>isort(1) - sort Python import definitions</p>
<dl> 
<dt>Additional documentation for isort is available online at</dt> 
 
<dt>https://pycqa.github.io/isort/</dt> 

</dl>
