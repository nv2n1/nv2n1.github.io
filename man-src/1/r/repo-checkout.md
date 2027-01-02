---
title: "repo-checkout(1)"
name: "repo-checkout"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-checkout/"
description: "repo – repo checkout – manual page for repo checkout"
---

<p>repo – repo checkout - manual page for repo checkout</p> <h2>SYNOPSIS</h2>
<pre><code>repo checkout &lt;branchname&gt; [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Checkout a branch for development</p> <h2>OPTIONS</h2>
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
<p>Run `repo help checkout` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo checkout' command checks out an existing branch that was previously created by 'repo start'.</p>
<p>The command is equivalent to:</p>
<dl> 
 
<dd>repo forall [&lt;project&gt;...] <b>-c</b> git checkout &lt;branchname&gt;</dd>
</dl>
