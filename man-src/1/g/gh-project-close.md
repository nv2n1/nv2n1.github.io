---
title: "gh-project-close(1)"
name: "gh-project-close"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-close/"
description: "gh-project-close – Close a project"
---

<p>gh-project-close – Close a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project close [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--undo</b></dt> 
<dd>Reopen a closed project   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># close project &quot;1&quot; owned by monalisa
gh project close 1 --owner monalisa
# reopen closed project &quot;1&quot; owned by github
gh project close 1 --owner github --undo
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
