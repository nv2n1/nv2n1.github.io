---
title: "ravc2(1)"
name: "ravc2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ravc2/"
description: "ravc2 – Radare2 Version Control Interface"
---

<p><code>ravc2</code> – Radare2 Version Control Interface</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ravc2</code></td> <td>[<code>-qvhjH</code>] [<var>action</var>] [<var>args ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Provides a simple version control interface for Radare2 projects, functioning as both a Git frontend and a native versioning system for tracking project changes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-q</code></dt> 
<dd>Quiet mode</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information</dd> 
<dt><code>-h</code></dt> 
<dd>Show usage help message</dd> 
<dt><code>-H</code> [var]</dt> 
<dd>Display variable</dd> 
<dt><code>-j</code></dt> 
<dd>JSON output</dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><code>init</code> [git | rvc]</dt> 
<dd>Initialize a repository with the given version control system</dd> 
<dt><code>branch</code> [name]</dt> 
<dd>If a name is provided, create a branch with that name otherwise list branches</dd> 
<dt><code>commit</code> [message [files...]]</dt> 
<dd>Commit the files with the message</dd> 
<dt><code>checkout</code> [branch]</dt> 
<dd>Set the current branch to the given branch</dd> 
<dt><code>status</code></dt> 
<dd>Print a status message</dd> 
<dt><code>reset</code></dt> 
<dd>Remove all uncommited changes</dd> 
<dt><code>log</code></dt> 
<dd>Print all commits</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RAVC2_USER</code></dt> 
<dd>Override cfg.user value to author commit</dd>
</dl> <h2>EXAMPLES</h2>
<p>Initialize a new repository:</p>
<p> <br/> $ ravc2 init</p>
<p>Create a new file and add it:</p>
<p> <br/> $ echo &quot;Hello World&quot; &gt; README.md <br/> $ ravc2 add README.md</p>
<p>Check repository status:</p>
<p> <br/> $ ravc2 status</p>
<p>Create and switch to a new branch:</p>
<p> <br/> $ ravc2 branch feature-branch <br/> $ ravc2 checkout feature-branch</p>
<p>List all branches:</p>
<p> <br/> $ ravc2 branch</p>
<p>Commit changes:</p>
<p> <br/> $ ravc2 commit &quot;Add README file&quot; README.md</p>
<p>View commit history:</p>
<p> <br/> $ ravc2 log</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
