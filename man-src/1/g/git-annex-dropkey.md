---
title: "git-annex-dropkey(1)"
name: "git-annex-dropkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-dropkey/"
description: "git-annex-dropkey – drops annexed content for specified keys"
---

<p>git-annex-dropkey – drops annexed content for specified keys</p> <h2>SYNOPSIS</h2>
<pre><code>git annex dropkey [key ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command drops the annexed data for the specified keys from this repository.</p>
<p>This can be used to drop content for arbitrary keys, which do not need to have a file in the git repository pointing at them.</p>
<p>Warning: This command does not check that enough other copies of the content exist; using it can easily result in data loss.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--batch</b></dt> 
 
 
<dd>Enables batch mode, in which lines containing keys to drop are read from stdin.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-setkey(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
