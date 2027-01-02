---
title: "repo-forall(1)"
name: "repo-forall"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-forall/"
description: "repo – repo forall – manual page for repo forall"
---

<p>repo – repo forall - manual page for repo forall</p> <h2>SYNOPSIS</h2>
<pre><code>repo forall [&lt;project&gt;...] -c &lt;command&gt; [&lt;arg&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Run a shell command in each project</p>
<p>repo forall <b>-r</b> str1 [str2] ... <b>-c</b> &lt;command&gt; [&lt;arg&gt;...]</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd> 
<dt><b>-r</b>, <b>--regex</b></dt> 
<dd>execute the command only on projects matching regex or wildcard expression</dd> 
<dt><b>-i</b>, <b>--inverse-regex</b></dt> 
<dd>execute the command only on projects not matching regex or wildcard expression</dd> 
<dt><b>-g</b> GROUPS, <b>--groups</b>=<i>GROUPS</i></dt> 
<dd>execute the command only on projects matching the specified groups</dd> 
<dt><b>-c</b>, <b>--command</b></dt> 
<dd>command (and arguments) to execute</dd> 
<dt><b>-e</b>, <b>--abort-on-errors</b></dt> 
<dd>abort if a command exits unsuccessfully</dd> 
<dt><b>--ignore-missing</b></dt> 
<dd>silently skip &amp; do not exit non-zero due missing checkouts</dd> 
<dt><b>--interactive</b></dt> 
<dd>force interactive usage</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd> 
<dt><b>-p</b></dt> 
<dd>show project headers before output</dd>
</dl> <h3>Multi-manifest options:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl>
<p>Run `repo help forall` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>Executes the same shell command in each project.</p>
<p>The <b>-r</b> option allows running the command only on projects matching regex or wildcard expression.</p>
<p>By default, projects are processed non-interactively in parallel. If you want to run interactive commands, make sure to pass <b>--interactive</b> to force <b>--jobs</b> 1. While the processing order of projects is not guaranteed, the order of project output is stable.</p>
<p>Output Formatting</p>
<p>The <b>-p</b> option causes 'repo forall' to bind pipes to the command's stdin, stdout and stderr streams, and pipe all output into a continuous stream that is displayed in a single pager session. Project headings are inserted before the output of each command is displayed. If the command produces no output in a project, no heading is displayed.</p>
<p>The formatting convention used by <b>-p</b> is very suitable for some types of searching, e.g. `repo forall <b>-p</b> <b>-c</b> git log <b>-SFoo</b>` will print all commits that add or remove references to Foo.</p>
<p>The <b>-v</b> option causes 'repo forall' to display stderr messages if a command produces output only on stderr. Normally the <b>-p</b> option causes command output to be suppressed until the command produces at least one byte of output on stdout.</p>
<p>Environment</p>
<p>pwd is the project's working directory. If the current client is a mirror client, then pwd is the Git repository.</p>
<p>REPO_PROJECT is set to the unique name of the project.</p>
<p>REPO_PATH is the path relative the the root of the client.</p>
<p>REPO_OUTERPATH is the path of the sub manifest's root relative to the root of the client.</p>
<p>REPO_INNERPATH is the path relative to the root of the sub manifest.</p>
<p>REPO_REMOTE is the name of the remote system from the manifest.</p>
<p>REPO_LREV is the name of the revision from the manifest, translated to a local tracking branch. If you need to pass the manifest revision to a locally executed git command, use REPO_LREV.</p>
<p>REPO_RREV is the name of the revision from the manifest, exactly as written in the manifest.</p>
<p>REPO_COUNT is the total number of projects being iterated.</p>
<p>REPO_I is the current (1-based) iteration count. Can be used in conjunction with REPO_COUNT to add a simple progress indicator to your command.</p>
<p>REPO__* are any extra environment variables, specified by the &quot;annotation&quot; element under any project element. This can be useful for differentiating trees based on user-specific criteria, or simply annotating tree details.</p>
<p>shell positional arguments ($1, $2, .., $#) are set to any arguments following &lt;command&gt;.</p>
<p>Example: to list projects:</p>
<dl> 
 
<dd>repo forall <b>-c</b> 'echo $REPO_PROJECT'</dd>
</dl>
<p>Notice that $REPO_PROJECT is quoted to ensure it is expanded in the context of running &lt;command&gt; instead of in the calling shell.</p>
<p>Unless <b>-p</b> is used, stdin, stdout, stderr are inherited from the terminal and are not redirected.</p>
<p>If <b>-e</b> is used, when a command exits unsuccessfully, 'repo forall' will abort without iterating through the remaining projects.</p>
