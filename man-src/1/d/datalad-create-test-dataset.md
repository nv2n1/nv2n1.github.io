---
title: "datalad-create-test-dataset(1)"
name: "datalad-create-test-dataset"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-create-test-dataset/"
description: "datalad create-test-dataset – create test (meta-)dataset."
---

<p><b>datalad create-test-dataset</b> - create test (meta-)dataset.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad create-test-dataset [-h] [--spec SPEC] [--seed SEED] [--version] path</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>path</dt> 
<dd>path/name where to create (if specified, must not exist). Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--spec</b> <i>SPEC</i></dt> 
<dd>spec for hierarchy, defined as a min-max (min could be omitted to assume 0) defining how many (random number from min to max) of sub-datasets to generate at any given level of the hierarchy. Each level separated from each other with /. Example: 1-3/-2 would generate from 1 to 3 subdatasets at the top level, and up to two within those at the 2nd level. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--seed</b> <i>SEED</i></dt> 
<dd>seed for rng. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
