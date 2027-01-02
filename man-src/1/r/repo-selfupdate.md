---
title: "repo-selfupdate(1)"
name: "repo-selfupdate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-selfupdate/"
description: "repo – repo selfupdate – manual page for repo selfupdate"
---

<p>repo – repo selfupdate - manual page for repo selfupdate</p> <h2>SYNOPSIS</h2>
<pre><code>repo selfupdate</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Update repo to the latest version</p> <h2>OPTIONS</h2>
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
</dl> <h3>repo Version options:</h3>
<dl> 
<dt><b>--no-repo-verify</b></dt> 
<dd>do not verify repo source code</dd>
</dl>
<p>Run `repo help selfupdate` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo selfupdate' command upgrades repo to the latest version, if a newer version is available.</p>
<p>Normally this is done automatically by 'repo sync' and does not need to be performed by an end-user.</p>
