---
title: "git-annex-setpresentkey(1)"
name: "git-annex-setpresentkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-setpresentkey/"
description: "git-annex-setpresentkey – change records of where key is present"
---

<p>git-annex-setpresentkey – change records of where key is present</p> <h2>SYNOPSIS</h2>
<pre><code>git annex setpresentkey key uuid [1|0]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command changes git-annex's records about whether the specified key's content is present in a remote with the specified uuid.</p>
<p>Use 1 to indicate the key is present, or 0 to indicate the key is not present.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--batch</b></dt> 
 
 
<dd>Enables batch mode, in which lines are read from stdin. The line format is &quot;key uuid [1|0]&quot;</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
