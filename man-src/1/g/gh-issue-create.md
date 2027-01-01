---
title: "gh-issue-create(1)"
name: "gh-issue-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-create/"
description: "gh-issue-create – Create a new issue"
---

<p>gh-issue-create – Create a new issue</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create an issue on GitHub.</p>

<p>Adding an issue to projects requires authorization with the <b>project</b> scope. To authorize, run <b>gh auth refresh -s project</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--assignee</b> <b>&lt;login&gt;</b></dt> 
<dd>Assign people by their login. Use &quot;@me&quot; to self-assign.  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Supply a body. Will prompt for one otherwise.  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-l</b>, <b>--label</b> <b>&lt;name&gt;</b></dt> 
<dd>Add labels by name  </dd> 
<dt><b>-m</b>, <b>--milestone</b> <b>&lt;name&gt;</b></dt> 
<dd>Add the issue to a milestone by name  </dd> 
<dt><b>-p</b>, <b>--project</b> <b>&lt;name&gt;</b></dt> 
<dd>Add the issue to projects by name  </dd> 
<dt><b>--recover</b> <b>&lt;string&gt;</b></dt> 
<dd>Recover input from a failed run of create  </dd> 
<dt><b>-T</b>, <b>--template</b> <b>&lt;name&gt;</b></dt> 
<dd>Template name to use as starting body text  </dd> 
<dt><b>-t</b>, <b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Supply a title. Will prompt for one otherwise.  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the browser to create an issue   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh issue create --title &quot;I found a bug&quot; --body &quot;Nothing works&quot;
$ gh issue create --label &quot;bug,help wanted&quot;
$ gh issue create --label bug --label &quot;help wanted&quot;
$ gh issue create --assignee monalisa,hubot
$ gh issue create --assignee &quot;@me&quot;
$ gh issue create --project &quot;Roadmap&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
