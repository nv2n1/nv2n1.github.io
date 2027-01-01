---
title: "gh-project-link(1)"
name: "gh-project-link"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-link/"
description: "gh-project-link – Link a project to a repository or a team"
---

<p>gh-project-link – Link a project to a repository or a team</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project link [&lt;number&gt;] [flag] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>The repository to be linked to this project  </dd> 
<dt><b>-T</b>, <b>--team</b> <b>&lt;string&gt;</b></dt> 
<dd>The team to be linked to this project   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># link monalisa's project 1 to her repository &quot;my_repo&quot;
gh project link 1 --owner monalisa --repo my_repo
# link monalisa's organization's project 1 to her team &quot;my_team&quot;
gh project link 1 --owner my_organization --team my_team
# link monalisa's project 1 to the repository of current directory if neither --repo nor --team is specified
gh project link 1
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
