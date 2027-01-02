---
title: "repo-overview(1)"
name: "repo-overview"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-overview/"
description: "repo – repo overview – manual page for repo overview"
---

<p>repo – repo overview - manual page for repo overview</p> <h2>SYNOPSIS</h2>
<pre><code>repo overview [--current-branch] [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Display overview of unmerged project branches</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b>, <b>--current-branch</b></dt> 
<dd>consider only checked out branches</dd> 
<dt><b>--no-current-branch</b></dt> 
<dd>consider all local branches</dd>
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
<p>Run `repo help overview` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo overview' command is used to display an overview of the projects branches, and list any local commits that have not yet been merged into the project.</p>
<p>The <b>-c</b>/--current-branch option can be used to restrict the output to only branches currently checked out in each project. By default, all branches are displayed.</p>
