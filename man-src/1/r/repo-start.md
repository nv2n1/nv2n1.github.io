---
title: "repo-start(1)"
name: "repo-start"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-start/"
description: "repo – repo start – manual page for repo start"
---

<p>repo – repo start - manual page for repo start</p> <h2>SYNOPSIS</h2>
<pre><code>repo start &lt;newbranchname&gt; [--all | &lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Start a new branch for development</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd> 
<dt><b>--all</b></dt> 
<dd>begin branch in all projects</dd> 
<dt><b>-r</b> REVISION, <b>--rev</b>=<i>REVISION</i>, <b>--revision</b>=<i>REVISION</i></dt> 
<dd>point branch at this revision instead of upstream</dd> 
<dt><b>--head</b>, <b>--HEAD</b></dt> 
<dd>abbreviation for <b>--rev</b> HEAD</dd>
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
<p>Run `repo help start` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>'repo start' begins a new branch of development, starting from the revision specified in the manifest.</p>
