---
title: "gh-project-field-list(1)"
name: "gh-project-field-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-field-list/"
description: "gh-project-field-list – List the fields in a project"
---

<p>gh-project-field-list – List the fields in a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project field-list number [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of fields to fetch  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># list fields in the current user's project &quot;1&quot;
gh project field-list 1 --owner &quot;@me&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
