---
title: "repo-info(1)"
name: "repo-info"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-info/"
description: "repo – repo info – manual page for repo info"
---

<p>repo – repo info - manual page for repo info</p> <h2>SYNOPSIS</h2>
<pre><code>repo info [-dl] [-o [-c]] [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Get info on the manifest branch, current branch or unmerged branches</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b>, <b>--diff</b></dt> 
<dd>show full info and commit diff including remote branches</dd> 
<dt><b>-o</b>, <b>--overview</b></dt> 
<dd>show overview of all local commits</dd> 
<dt><b>-c</b>, <b>--current-branch</b></dt> 
<dd>consider only checked out branches</dd> 
<dt><b>--no-current-branch</b></dt> 
<dd>consider all local branches</dd> 
<dt><b>-l</b>, <b>--local-only</b></dt> 
<dd>disable all remote operations</dd>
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
<p>Run `repo help info` to view the detailed manual.</p>
