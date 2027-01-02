---
title: "pkgos-parse-requirements(8)"
name: "pkgos-parse-requirements"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-parse-requirements/"
description: "pkgos-parse-requirements – output list of project requirements"
---

<p>pkgos-parse-requirements – output list of project requirements</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgos-parse-requirements [-h] [file_for_parsing]</code></pre><h2>DESCRIPTION</h2>
<p>This utility attempts to parse an OpenStack requirements.txt file as input, and produce a list of Debian dependencies as output.</p>
<p>It takes the first argument as the file to parse. If this utility is called without a parameter, it will attempt to read the requirements.txt and test-requirements.txt file.</p>
<p>Note that this is far from perfect, and that you *WILL* need to manually check for the dependencies.</p>
<p><b>*CASES OF MANUAL EDDITING*:</b></p>
<dl> 
<dt>Some packages should never be in the dependencies in Debian as they are</dt> 
<dd>included in Python (version 2 or 3). If you find one that is missing, just add it to the BLACK_LIST(for missing packages of Python 2) and/or the BLACK_LIST_PY3 (for missing packages of Python 3).  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>output this page  </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
 <h2>AUTHOR</h2>
<p>Script is written by Thomas Goirand &lt;zigo@debian.org&gt;</p>
<dl> 
<dt>Man page is written by Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</dt> 

</dl>
