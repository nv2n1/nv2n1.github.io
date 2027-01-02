---
title: "repo-abandon(1)"
name: "repo-abandon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-abandon/"
description: "repo – repo abandon – manual page for repo abandon"
---

<p>repo – repo abandon - manual page for repo abandon</p> <h2>SYNOPSIS</h2>
<pre><code>repo abandon [--all | &lt;branchname&gt;] [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Permanently abandon a development branch</p>
<p>This subcommand permanently abandons a development branch by deleting it (and all its history) from your local repository.</p>
<p>It is equivalent to &quot;git branch <b>-D</b> &lt;branchname&gt;&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd> 
<dt><b>--all</b></dt> 
<dd>delete all branches in all projects</dd>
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
<p>Run `repo help abandon` to view the detailed manual.</p>
