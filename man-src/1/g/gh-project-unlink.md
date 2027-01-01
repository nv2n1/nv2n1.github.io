---
title: "gh-project-unlink(1)"
name: "gh-project-unlink"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-unlink/"
description: "gh-project-unlink – Unlink a project from a repository or a team"
---

<p>gh-project-unlink – Unlink a project from a repository or a team</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project unlink [&lt;number&gt;] [flag] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>The repository to be unlinked from this project  </dd> 
<dt><b>-T</b>, <b>--team</b> <b>&lt;string&gt;</b></dt> 
<dd>The team to be unlinked from this project   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># unlink monalisa's project 1 from her repository &quot;my_repo&quot;
gh project unlink 1 --owner monalisa --repo my_repo
# unlink monalisa's organization's project 1 from her team &quot;my_team&quot;
gh project unlink 1 --owner my_organization --team my_team
# unlink monalisa's project 1 from the repository of current directory if neither --repo nor --team is specified
gh project unlink 1
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
