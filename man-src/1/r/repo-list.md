---
title: "repo-list(1)"
name: "repo-list"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-list/"
description: "repo – repo list – manual page for repo list"
---

<p>repo – repo list - manual page for repo list</p> <h2>SYNOPSIS</h2>
<pre><code>repo list [-f] [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>List projects and their associated directories</p>
<p>repo list [-f] <b>-r</b> str1 [str2]...</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b>, <b>--regex</b></dt> 
<dd>filter the project list based on regex or wildcard matching of strings</dd> 
<dt><b>-g</b> GROUPS, <b>--groups</b>=<i>GROUPS</i></dt> 
<dd>filter the project list based on the groups the project is in</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>show projects regardless of checkout state</dd> 
<dt><b>-n</b>, <b>--name-only</b></dt> 
<dd>display only the name of the repository</dd> 
<dt><b>-p</b>, <b>--path-only</b></dt> 
<dd>display only the path of the repository</dd> 
<dt><b>-f</b>, <b>--fullpath</b></dt> 
<dd>display the full work tree path instead of the relative path</dd> 
<dt><b>--relative-to</b>=<i>PATH</i></dt> 
<dd>display paths relative to this one (default: top of repo client checkout)</dd>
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
<p>Run `repo help list` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>List all projects; pass '.' to list the project for the cwd.</p>
<p>By default, only projects that currently exist in the checkout are shown. If you want to list all projects (using the specified filter settings), use the <b>--all</b> option. If you want to show all projects regardless of the manifest groups, then also pass <b>--groups</b> all.</p>
<p>This is similar to running: repo forall <b>-c</b> 'echo &quot;$REPO_PATH : $REPO_PROJECT&quot;'.</p>
