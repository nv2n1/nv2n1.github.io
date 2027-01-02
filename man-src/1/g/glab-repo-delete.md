---
title: "glab-repo-delete(1)"
name: "glab-repo-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-delete/"
description: "glab-repo-delete – Delete an existing repository on GitLab."
---

<p>glab-repo-delete – Delete an existing repository on GitLab.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo delete [/] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete an existing repository on GitLab.</p>

 <h2>OPTIONS</h2>
<p><b>-y</b>, <b>--yes</b>[=false] 	Skip the confirmation prompt and immediately delete the repository.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># Delete a personal repository.
$ glab repo delete dotfiles
# Delete a repository in a GitLab group, or another repository
# you have write access to:
$ glab repo delete mygroup/dotfiles
$ glab repo delete myorg/mynamespace/dotfiles
 
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
