---
title: "gh-project-view(1)"
name: "gh-project-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-view/"
description: "gh-project-view – View a project"
---

<p>gh-project-view – View a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project view [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open a project in the browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># view the current user's project &quot;1&quot;
gh project view 1
# open user monalisa's project &quot;1&quot; in the browser
gh project view 1 --owner monalisa --web
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
