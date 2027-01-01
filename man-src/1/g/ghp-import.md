---
title: "ghp-import(1)"
name: "ghp-import"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghp-import/"
description: "ghp-import – Easily import docs to your gh-pages branch"
---

<p>ghp-import – Easily import docs to your gh-pages branch</p> <h2>SYNOPSIS</h2>
<pre><code>ghp-import [OPTIONS] DIRECTORY</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Include a .nojekyll file in the branch.</dd> 
<dt><b>-m</b> MESG</dt> 
<dd>The commit message to use on the target branch.</dd> 
<dt><b>-p</b></dt> 
<dd>Push the branch to origin/{branch} after committing.</dd> 
<dt><b>-r</b> REMOTE</dt> 
<dd>The name of the remote to push to. [origin]</dd> 
<dt><b>-b</b> BRANCH</dt> 
<dd>Name of the branch to write to. [gh-pages]</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd>
</dl>
