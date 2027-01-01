---
title: "gh-project-item-add(1)"
name: "gh-project-item-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-item-add/"
description: "gh-project-item-add – Add a pull request or an issue to a project"
---

<p>gh-project-item-add – Add a pull request or an issue to a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project item-add [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--url</b> <b>&lt;string&gt;</b></dt> 
<dd>URL of the issue or pull request to add to the project   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># add an item to monalisa's project &quot;1&quot;
gh project item-add 1 --owner monalisa --url https://github.com/monalisa/myproject/issues/23
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
