---
title: "glab-repo-view(1)"
name: "glab-repo-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-view/"
description: "glab-repo-view – View a project or repository."
---

<p>glab-repo-view – View a project or repository.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo view [repository] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display the description and README of a project, or open it in the browser.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	View a specific branch of the repository.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-w</b>, <b>--web</b>[=false] 	Open a project in the browser.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># View project information for the current directory.
# Must be a Git repository.
$ glab repo view
# View project information of specified name.
$ glab repo view my-project
$ glab repo view user/repo
$ glab repo view group/namespace/repo
# Specify repository by full [Git] URL.
$ glab repo view git@gitlab.com:user/repo.git
$ glab repo view https://gitlab.company.org/user/repo
$ glab repo view https://gitlab.company.org/user/repo.git
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
