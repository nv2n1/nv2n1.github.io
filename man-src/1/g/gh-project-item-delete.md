---
title: "gh-project-item-delete(1)"
name: "gh-project-item-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-item-delete/"
description: "gh-project-item-delete – Delete an item from a project by ID"
---

<p>gh-project-item-delete – Delete an item from a project by ID</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project item-delete [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>--id</b> <b>&lt;string&gt;</b></dt> 
<dd>ID of the item to delete  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># delete an item in the current user's project &quot;1&quot;
gh project item-delete 1 --owner &quot;@me&quot; --id &lt;item-ID&gt;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
