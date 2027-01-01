---
title: "gh-project-copy(1)"
name: "gh-project-copy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-copy/"
description: "gh-project-copy – Copy a project"
---

<p>gh-project-copy – Copy a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project copy [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--drafts</b></dt> 
<dd>Include draft issues when copying  </dd> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--source-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the source owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>--target-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the target owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Title for the new project   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># copy project &quot;1&quot; owned by monalisa to github
gh project copy 1 --source-owner monalisa --target-owner github --title &quot;a new project&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
