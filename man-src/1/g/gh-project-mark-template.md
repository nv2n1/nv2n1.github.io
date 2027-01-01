---
title: "gh-project-mark-template(1)"
name: "gh-project-mark-template"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-mark-template/"
description: "gh-project-mark-template – Mark a project as a template"
---

<p>gh-project-mark-template – Mark a project as a template</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project mark-template [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the org owner.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--undo</b></dt> 
<dd>Unmark the project as a template.   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># mark the github org's project &quot;1&quot; as a template
gh project mark-template 1 --owner &quot;github&quot;
# unmark the github org's project &quot;1&quot; as a template
gh project mark-template 1 --owner &quot;github&quot; --undo
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
