---
title: "gh-pr-create(1)"
name: "gh-pr-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-create/"
description: "gh-pr-create – Create a pull request"
---

<p>gh-pr-create – Create a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a pull request on GitHub.</p>

<p>When the current branch isn't fully pushed to a git remote, a prompt will ask where to push the branch and offer an option to fork the base repository. Use <b>--head</b> to explicitly skip any forking or pushing behavior.</p>

<p>A prompt will also ask for the title and the body of the pull request. Use <b>--title</b> and <b>--body</b> to skip this, or use <b>--fill</b> to autofill these values from git commits. It's important to notice that if the <b>--title</b> and/or <b>--body</b> are also provided alongside <b>--fill</b>, the values specified by <b>--title</b> and/or <b>--body</b> will take precedence and overwrite any autofilled content.</p>

<p>Link an issue to the pull request by referencing the issue in the body of the pull request. If the body text mentions <b>Fixes #123</b> or <b>Closes #123</b>, the referenced issue will automatically get closed when the pull request gets merged.</p>

<p>By default, users with write access to the base repository can push new commits to the head branch of the pull request. Disable this with <b>--no-maintainer-edit</b>.</p>

<p>Adding a pull request to projects requires authorization with the <b>project</b> scope. To authorize, run <b>gh auth refresh -s project</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--assignee</b> <b>&lt;login&gt;</b></dt> 
<dd>Assign people by their login. Use &quot;@me&quot; to self-assign.  </dd> 
<dt><b>-B</b>, <b>--base</b> <b>&lt;branch&gt;</b></dt> 
<dd>The branch into which you want your code merged  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Body for the pull request  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-d</b>, <b>--draft</b></dt> 
<dd>Mark pull request as a draft  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print details instead of creating the PR. May still push git changes.  </dd> 
<dt><b>-f</b>, <b>--fill</b></dt> 
<dd>Use commit info for title and body  </dd> 
<dt><b>--fill-first</b></dt> 
<dd>Use first commit info for title and body  </dd> 
<dt><b>--fill-verbose</b></dt> 
<dd>Use commits msg+body for description  </dd> 
<dt><b>-H</b>, <b>--head</b> <b>&lt;branch&gt;</b></dt> 
<dd>The branch that contains commits for your pull request (default [current branch])  </dd> 
<dt><b>-l</b>, <b>--label</b> <b>&lt;name&gt;</b></dt> 
<dd>Add labels by name  </dd> 
<dt><b>-m</b>, <b>--milestone</b> <b>&lt;name&gt;</b></dt> 
<dd>Add the pull request to a milestone by name  </dd> 
<dt><b>--no-maintainer-edit</b></dt> 
<dd>Disable maintainer's ability to modify pull request  </dd> 
<dt><b>-p</b>, <b>--project</b> <b>&lt;name&gt;</b></dt> 
<dd>Add the pull request to projects by name  </dd> 
<dt><b>--recover</b> <b>&lt;string&gt;</b></dt> 
<dd>Recover input from a failed run of create  </dd> 
<dt><b>-r</b>, <b>--reviewer</b> <b>&lt;handle&gt;</b></dt> 
<dd>Request reviews from people or teams by their handle  </dd> 
<dt><b>-T</b>, <b>--template</b> <b>&lt;file&gt;</b></dt> 
<dd>Template file to use as starting body text  </dd> 
<dt><b>-t</b>, <b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Title for the pull request  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the web browser to create a pull request   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh pr create --title &quot;The bug is fixed&quot; --body &quot;Everything works again&quot;
$ gh pr create --reviewer monalisa,hubot  --reviewer myorg/team-name
$ gh pr create --project &quot;Roadmap&quot;
$ gh pr create --base develop --head monalisa:feature
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
