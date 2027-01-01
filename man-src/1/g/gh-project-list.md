---
title: "gh-project-list(1)"
name: "gh-project-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-list/"
description: "gh-project-list – List the projects for an owner"
---

<p>gh-project-list – List the projects for an owner</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project list [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--closed</b></dt> 
<dd>Include closed projects  </dd> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of projects to fetch  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open projects list in the browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># list the current user's projects
gh project list
# list the projects for org github including closed projects
gh project list --owner github --closed
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
