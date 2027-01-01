---
title: "gh-pr-edit(1)"
name: "gh-pr-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-edit/"
description: "gh-pr-edit – Edit a pull request"
---

<p>gh-pr-edit – Edit a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr edit [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Edit a pull request.</p>

<p>Without an argument, the pull request that belongs to the current branch is selected.</p>

<p>Editing a pull request's projects requires authorization with the <b>project</b> scope. To authorize, run <b>gh auth refresh -s project</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-assignee</b> <b>&lt;login&gt;</b></dt> 
<dd>Add assigned users by their login. Use &quot;@me&quot; to assign yourself.  </dd> 
<dt><b>--add-label</b> <b>&lt;name&gt;</b></dt> 
<dd>Add labels by name  </dd> 
<dt><b>--add-project</b> <b>&lt;name&gt;</b></dt> 
<dd>Add the pull request to projects by name  </dd> 
<dt><b>--add-reviewer</b> <b>&lt;login&gt;</b></dt> 
<dd>Add reviewers by their login.  </dd> 
<dt><b>-B</b>, <b>--base</b> <b>&lt;branch&gt;</b></dt> 
<dd>Change the base branch for this pull request  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Set the new body.  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-m</b>, <b>--milestone</b> <b>&lt;name&gt;</b></dt> 
<dd>Edit the milestone the pull request belongs to by name  </dd> 
<dt><b>--remove-assignee</b> <b>&lt;login&gt;</b></dt> 
<dd>Remove assigned users by their login. Use &quot;@me&quot; to unassign yourself.  </dd> 
<dt><b>--remove-label</b> <b>&lt;name&gt;</b></dt> 
<dd>Remove labels by name  </dd> 
<dt><b>--remove-project</b> <b>&lt;name&gt;</b></dt> 
<dd>Remove the pull request from projects by name  </dd> 
<dt><b>--remove-reviewer</b> <b>&lt;login&gt;</b></dt> 
<dd>Remove reviewers by their login.  </dd> 
<dt><b>-t</b>, <b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Set the new title.   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh pr edit 23 --title &quot;I found a bug&quot; --body &quot;Nothing works&quot;
$ gh pr edit 23 --add-label &quot;bug,help wanted&quot; --remove-label &quot;core&quot;
$ gh pr edit 23 --add-reviewer monalisa,hubot  --remove-reviewer myorg/team-name
$ gh pr edit 23 --add-assignee &quot;@me&quot; --remove-assignee monalisa,hubot
$ gh pr edit 23 --add-project &quot;Roadmap&quot; --remove-project v1,v2
$ gh pr edit 23 --milestone &quot;Version 1&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
