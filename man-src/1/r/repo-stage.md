---
title: "repo-stage(1)"
name: "repo-stage"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-stage/"
description: "repo – repo stage – manual page for repo stage"
---

<p>repo – repo stage - manual page for repo stage</p> <h2>SYNOPSIS</h2>
<pre><code>repo stage -i [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Stage file(s) for commit</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>use interactive staging</dd>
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
<p>Run `repo help stage` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo stage' command stages files to prepare the next commit.</p>
