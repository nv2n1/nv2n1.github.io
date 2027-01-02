---
title: "repo-help(1)"
name: "repo-help"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-help/"
description: "repo – repo help – manual page for repo help"
---

<p>repo – repo help - manual page for repo help</p> <h2>SYNOPSIS</h2>
<pre><code>repo help [--all|command]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Display detailed help on a command</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>show the complete list of commands</dd> 
<dt><b>--help-all</b></dt> 
<dd>show the <b>--help</b> of all commands</dd>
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
<p>Run `repo help help` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>Displays detailed usage information about a command.</p>
