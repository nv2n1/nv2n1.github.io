---
title: "repo-cherry-pick(1)"
name: "repo-cherry-pick"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-cherry-pick/"
description: "repo – repo cherry-pick – manual page for repo cherry-pick"
---

<p>repo – repo cherry-pick - manual page for repo cherry-pick</p> <h2>SYNOPSIS</h2>
<pre><code>repo cherry-pick &lt;sha1&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Cherry-pick a change.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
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
<p>Run `repo help cherry-pick` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>'repo cherry-pick' cherry-picks a change from one branch to another. The change id will be updated, and a reference to the old change id will be added.</p>
