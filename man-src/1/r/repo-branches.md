---
title: "repo-branches(1)"
name: "repo-branches"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-branches/"
description: "repo – repo branches – manual page for repo branches"
---

<p>repo – repo branches - manual page for repo branches</p> <h2>SYNOPSIS</h2>
<pre><code>repo branches [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>View current topic branches</p>
<p>Summarizes the currently available topic branches.</p>
<p># Branch Display</p>
<p>The branch display output by this command is organized into four columns of information; for example:</p>
<dl> 
<dt>*P nocolor</dt> 
<dd>| in repo</dd> 
<dt>repo2</dt> 
<dd>|</dd>
</dl>
<p>The first column contains a * if the branch is the currently checked out branch in any of the specified projects, or a blank if no project has the branch checked out.</p>
<p>The second column contains either blank, p or P, depending upon the upload status of the branch.</p>
<dl> 
 
<dd>(blank): branch not yet published by repo upload</dd> 
 
<dd>P: all commits were published by repo upload p: only some commits were published by repo upload</dd>
</dl>
<p>The third column contains the branch name.</p>
<p>The fourth column (after the | separator) lists the projects that the branch appears in, or does not appear in. If no project list is shown, then the branch appears in all projects.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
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
<p>Run `repo help branches` to view the detailed manual.</p>
