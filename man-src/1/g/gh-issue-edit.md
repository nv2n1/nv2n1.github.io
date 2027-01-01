---
title: "gh-issue-edit(1)"
name: "gh-issue-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-edit/"
description: "gh-issue-edit – Edit issues"
---

<p>gh-issue-edit – Edit issues</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue edit {&lt;numbers&gt; | &lt;urls&gt;} [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Edit one or more issues within the same repository.</p>

<p>Editing issues' projects requires authorization with the <b>project</b> scope. To authorize, run <b>gh auth refresh -s project</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-assignee</b> <b>&lt;login&gt;</b></dt> 
<dd>Add assigned users by their login. Use &quot;@me&quot; to assign yourself.  </dd> 
<dt><b>--add-label</b> <b>&lt;name&gt;</b></dt> 
<dd>Add labels by name  </dd> 
<dt><b>--add-project</b> <b>&lt;name&gt;</b></dt> 
<dd>Add the issue to projects by name  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Set the new body.  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-m</b>, <b>--milestone</b> <b>&lt;name&gt;</b></dt> 
<dd>Edit the milestone the issue belongs to by name  </dd> 
<dt><b>--remove-assignee</b> <b>&lt;login&gt;</b></dt> 
<dd>Remove assigned users by their login. Use &quot;@me&quot; to unassign yourself.  </dd> 
<dt><b>--remove-label</b> <b>&lt;name&gt;</b></dt> 
<dd>Remove labels by name  </dd> 
<dt><b>--remove-project</b> <b>&lt;name&gt;</b></dt> 
<dd>Remove the issue from projects by name  </dd> 
<dt><b>-t</b>, <b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Set the new title.   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh issue edit 23 --title &quot;I found a bug&quot; --body &quot;Nothing works&quot;
$ gh issue edit 23 --add-label &quot;bug,help wanted&quot; --remove-label &quot;core&quot;
$ gh issue edit 23 --add-assignee &quot;@me&quot; --remove-assignee monalisa,hubot
$ gh issue edit 23 --add-project &quot;Roadmap&quot; --remove-project v1,v2
$ gh issue edit 23 --milestone &quot;Version 1&quot;
$ gh issue edit 23 --body-file body.txt
$ gh issue edit 23 34 --add-label &quot;help wanted&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
