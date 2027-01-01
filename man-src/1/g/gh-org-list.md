---
title: "gh-org-list(1)"
name: "gh-org-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-org-list/"
description: "gh-org-list – List organizations for the authenticated user."
---

<p>gh-org-list – List organizations for the authenticated user.</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh org list [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of organizations to list   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># List the first 30 organizations
$ gh org list
# List more organizations
$ gh org list --limit 100
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-org(1)</b></p>
