---
title: "repo-gc(1)"
name: "repo-gc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-gc/"
description: "repo – repo gc – manual page for repo gc"
---

<p>repo – repo gc - manual page for repo gc</p> <h2>SYNOPSIS</h2>
<pre><code>repo gc</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Cleaning up internal repo and Git state.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>do everything except actually delete</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>answer yes to all safe prompts</dd> 
<dt><b>--repack</b></dt> 
<dd>repack all projects that use partial clone with filter=blob:none</dd>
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
<p>Run `repo help gc` to view the detailed manual.</p>
