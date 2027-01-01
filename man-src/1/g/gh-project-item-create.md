---
title: "gh-project-item-create(1)"
name: "gh-project-item-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-item-create/"
description: "gh-project-item-create – Create a draft issue item in a project"
---

<p>gh-project-item-create – Create a draft issue item in a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project item-create [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Body for the draft issue  </dd> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Title for the draft issue   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># create a draft issue in the current user's project &quot;1&quot;
gh project item-create 1 --owner &quot;@me&quot; --title &quot;new item&quot; --body &quot;new item body&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
