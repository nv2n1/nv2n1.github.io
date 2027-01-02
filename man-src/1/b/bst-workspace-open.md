---
title: "bst-workspace-open(1)"
name: "bst-workspace-open"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-workspace-open/"
description: "bst-workspace-open – Open a new workspace"
---

<p>bst-workspace-open – Open a new workspace</p> <h2>SYNOPSIS</h2>
<pre><code>bst workspace open [OPTIONS] ELEMENTS...</code></pre><h2>DESCRIPTION</h2>
<p>Open a workspace for manual source modification</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-checkout</b></dt> 
<dd>Do not checkout the source, only link to the given directory</dd> 
<dt><b>-f,</b> --force</dt> 
<dd>The workspace will be created even if the directory in which it will be created is not empty or if a workspace for that element already exists</dd> 
<dt><b>--directory</b> DIRECTORY</dt> 
<dd>Only for use when a single Element is given: Set the directory to use to create the workspace</dd> 
<dt><b>--source-remote</b> REMOTE</dt> 
<dd>A remote for downloading cached sources</dd> 
<dt><b>--ignore-project-source-remotes</b></dt> 
<dd>Ignore remote source cache servers recommended by projects</dd>
</dl>
