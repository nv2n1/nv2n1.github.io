---
title: "repo-rebase(1)"
name: "repo-rebase"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-rebase/"
description: "repo – repo rebase – manual page for repo rebase"
---

<p>repo – repo rebase - manual page for repo rebase</p> <h2>SYNOPSIS</h2>
<pre><code>repo rebase {[&lt;project&gt;...] | -i &lt;project&gt;...}</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Rebase local branches on upstream branch</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--fail-fast</b></dt> 
<dd>stop rebasing after first error is hit</dd> 
<dt><b>-f</b>, <b>--force-rebase</b></dt> 
<dd>pass <b>--force-rebase</b> to git rebase</dd> 
<dt><b>--no-ff</b></dt> 
<dd>pass <b>--no-ff</b> to git rebase</dd> 
<dt><b>--autosquash</b></dt> 
<dd>pass <b>--autosquash</b> to git rebase</dd> 
<dt><b>--whitespace</b>=<i>WS</i></dt> 
<dd>pass <b>--whitespace</b> to git rebase</dd> 
<dt><b>--auto-stash</b></dt> 
<dd>stash local modifications before starting</dd> 
<dt><b>-m</b>, <b>--onto-manifest</b></dt> 
<dd>rebase onto the manifest version instead of upstream HEAD (this helps to make sure the local tree stays consistent if you previously synced to a manifest)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>interactive rebase (single project only)</dd>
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
<p>Run `repo help rebase` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>'repo rebase' uses git rebase to move local changes in the current topic branch to the HEAD of the upstream history, useful when you have made commits in a topic branch but need to incorporate new upstream changes &quot;underneath&quot; them.</p>
