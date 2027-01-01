---
title: "gh-repo-delete(1)"
name: "gh-repo-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-delete/"
description: "gh-repo-delete – Delete a repository"
---

<p>gh-repo-delete – Delete a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo delete [&lt;repository&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete a GitHub repository.</p>

<p>With no argument, deletes the current repository. Otherwise, deletes the specified repository.</p>

<p>Deletion requires authorization with the &quot;delete_repo&quot; scope. To authorize, run &quot;gh auth refresh -s delete_repo&quot;</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--yes</b></dt> 
<dd>confirm deletion without prompting   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
