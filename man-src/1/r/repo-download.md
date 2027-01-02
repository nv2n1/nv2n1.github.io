---
title: "repo-download(1)"
name: "repo-download"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-download/"
description: "repo – repo download – manual page for repo download"
---

<p>repo – repo download - manual page for repo download</p> <h2>SYNOPSIS</h2>
<pre><code>repo download {[project] change[/patchset]}...</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Download and checkout a change</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b> BRANCH, <b>--branch</b>=<i>BRANCH</i></dt> 
<dd>create a new branch first</dd> 
<dt><b>-c</b>, <b>--cherry-pick</b></dt> 
<dd>cherry-pick instead of checkout</dd> 
<dt><b>-x</b>, <b>--record-origin</b></dt> 
<dd>pass <b>-x</b> when cherry-picking</dd> 
<dt><b>-r</b>, <b>--revert</b></dt> 
<dd>revert instead of checkout</dd> 
<dt><b>-f</b>, <b>--ff-only</b></dt> 
<dd>force fast-forward merge</dd>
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
<p>Run `repo help download` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo download' command downloads a change from the review system and makes it available in your project's local working directory. If no project is specified try to use current directory as a project.</p>
