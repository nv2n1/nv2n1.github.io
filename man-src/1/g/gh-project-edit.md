---
title: "gh-project-edit(1)"
name: "gh-project-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-edit/"
description: "gh-project-edit – Edit a project"
---

<p>gh-project-edit – Edit a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project edit [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--description</b> <b>&lt;string&gt;</b></dt> 
<dd>New description of the project  </dd> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>--readme</b> <b>&lt;string&gt;</b></dt> 
<dd>New readme for the project  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>New title for the project  </dd> 
<dt><b>--visibility</b> <b>&lt;string&gt;</b></dt> 
<dd>Change project visibility: {PUBLIC|PRIVATE}   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># edit the title of monalisa's project &quot;1&quot;
gh project edit 1 --owner monalisa --title &quot;New title&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
