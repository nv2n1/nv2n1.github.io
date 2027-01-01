---
title: "gh-project(1)"
name: "gh-project"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project/"
description: "gh-project – Work with GitHub Projects."
---

<p>gh-project – Work with GitHub Projects.</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work with GitHub Projects. Note that the token you are using must have 'project' scope, which is not set by default. You can verify your token scope by running 'gh auth status' and add the project scope by running 'gh auth refresh -s project'.</p>

 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-project-close(1)</b></dt> 
<dd>Close a project  </dd> 
<dt><b>gh-project-copy(1)</b></dt> 
<dd>Copy a project  </dd> 
<dt><b>gh-project-create(1)</b></dt> 
<dd>Create a project  </dd> 
<dt><b>gh-project-delete(1)</b></dt> 
<dd>Delete a project  </dd> 
<dt><b>gh-project-edit(1)</b></dt> 
<dd>Edit a project  </dd> 
<dt><b>gh-project-field-create(1)</b></dt> 
<dd>Create a field in a project  </dd> 
<dt><b>gh-project-field-delete(1)</b></dt> 
<dd>Delete a field in a project  </dd> 
<dt><b>gh-project-field-list(1)</b></dt> 
<dd>List the fields in a project  </dd> 
<dt><b>gh-project-item-add(1)</b></dt> 
<dd>Add a pull request or an issue to a project  </dd> 
<dt><b>gh-project-item-archive(1)</b></dt> 
<dd>Archive an item in a project  </dd> 
<dt><b>gh-project-item-create(1)</b></dt> 
<dd>Create a draft issue item in a project  </dd> 
<dt><b>gh-project-item-delete(1)</b></dt> 
<dd>Delete an item from a project by ID  </dd> 
<dt><b>gh-project-item-edit(1)</b></dt> 
<dd>Edit an item in a project  </dd> 
<dt><b>gh-project-item-list(1)</b></dt> 
<dd>List the items in a project  </dd> 
<dt><b>gh-project-link(1)</b></dt> 
<dd>Link a project to a repository or a team  </dd> 
<dt><b>gh-project-list(1)</b></dt> 
<dd>List the projects for an owner  </dd> 
<dt><b>gh-project-mark-template(1)</b></dt> 
<dd>Mark a project as a template  </dd> 
<dt><b>gh-project-unlink(1)</b></dt> 
<dd>Unlink a project from a repository or a team  </dd> 
<dt><b>gh-project-view(1)</b></dt> 
<dd>View a project   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh project create --owner monalisa --title &quot;Roadmap&quot;
$ gh project view 1 --owner cli --web
$ gh project field-list 1 --owner cli
$ gh project item-list 1 --owner cli
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
