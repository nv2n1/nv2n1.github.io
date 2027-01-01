---
title: "gh-repo-edit(1)"
name: "gh-repo-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-edit/"
description: "gh-repo-edit – Edit repository settings"
---

<p>gh-repo-edit – Edit repository settings</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo edit [&lt;repository&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Edit repository settings.</p>

<p>To toggle a setting off, use the <b>--&lt;flag&gt;=false</b> syntax.</p>

<p>Note that changing repository visibility to private will cause loss of stars and watchers.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-topic</b> <b>&lt;strings&gt;</b></dt> 
<dd>Add repository topic  </dd> 
<dt><b>--allow-forking</b></dt> 
<dd>Allow forking of an organization repository  </dd> 
<dt><b>--allow-update-branch</b></dt> 
<dd>Allow a pull request head branch that is behind its base branch to be updated  </dd> 
<dt><b>--default-branch</b> <b>&lt;name&gt;</b></dt> 
<dd>Set the default branch name for the repository  </dd> 
<dt><b>--delete-branch-on-merge</b></dt> 
<dd>Delete head branch when pull requests are merged  </dd> 
<dt><b>-d</b>, <b>--description</b> <b>&lt;string&gt;</b></dt> 
<dd>Description of the repository  </dd> 
<dt><b>--enable-auto-merge</b></dt> 
<dd>Enable auto-merge functionality  </dd> 
<dt><b>--enable-discussions</b></dt> 
<dd>Enable discussions in the repository  </dd> 
<dt><b>--enable-issues</b></dt> 
<dd>Enable issues in the repository  </dd> 
<dt><b>--enable-merge-commit</b></dt> 
<dd>Enable merging pull requests via merge commit  </dd> 
<dt><b>--enable-projects</b></dt> 
<dd>Enable projects in the repository  </dd> 
<dt><b>--enable-rebase-merge</b></dt> 
<dd>Enable merging pull requests via rebase  </dd> 
<dt><b>--enable-squash-merge</b></dt> 
<dd>Enable merging pull requests via squashed commit  </dd> 
<dt><b>--enable-wiki</b></dt> 
<dd>Enable wiki in the repository  </dd> 
<dt><b>-h</b>, <b>--homepage</b> <b>&lt;URL&gt;</b></dt> 
<dd>Repository home page URL  </dd> 
<dt><b>--remove-topic</b> <b>&lt;strings&gt;</b></dt> 
<dd>Remove repository topic  </dd> 
<dt><b>--template</b></dt> 
<dd>Make the repository available as a template repository  </dd> 
<dt><b>--visibility</b> <b>&lt;string&gt;</b></dt> 
<dd>Change the visibility of the repository to {public,private,internal}   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># enable issues and wiki
gh repo edit --enable-issues --enable-wiki
# disable projects
gh repo edit --enable-projects=false
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
