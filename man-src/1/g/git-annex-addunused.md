---
title: "git-annex-addunused(1)"
name: "git-annex-addunused"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-addunused/"
description: "git-annex-addunused – add back unused files"
---

<p>git-annex-addunused – add back unused files</p> <h2>SYNOPSIS</h2>
<pre><code>git annex addunused [number|range ...]</code></pre><h2>DESCRIPTION</h2>
<p>Adds back files for the content corresponding to the numbers or ranges, as listed by the last <b>git annex unused</b>.</p>
<p>The files will have names starting with &quot;unused.&quot;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>The git-annex-common-options(1) can also be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-add(1)</p>
<p>git-annex-unused(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
