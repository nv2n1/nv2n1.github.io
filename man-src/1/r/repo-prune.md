---
title: "repo-prune(1)"
name: "repo-prune"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-prune/"
description: "repo – repo prune – manual page for repo prune"
---

<p>repo – repo prune - manual page for repo prune</p> <h2>SYNOPSIS</h2>
<pre><code>repo prune [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Prune (delete) already merged topics</p> <h2>OPTIONS</h2>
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
<p>Run `repo help prune` to view the detailed manual.</p>
