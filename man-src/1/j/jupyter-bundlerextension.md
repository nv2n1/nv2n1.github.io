---
title: "jupyter-bundlerextension(1)"
name: "jupyter-bundlerextension"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter-bundlerextension/"
description: "jupyter-bundlerextension – Manage Jupyter Notebook bundler extensions"
---

<p>jupyter-bundlerextension – Manage Jupyter Notebook bundler extensions</p>
 <h2>SYNOPSIS</h2>
<pre><code>jupyter bundlerextension [subcommand] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Enables and disables bundler extensions for the jupyter notebook, which implement various ways of packaging up a notebook along with necessary resources and dependencies.</p>
 <h2>SUBCOMMANDS</h2>
<p>list</p>
<dl> 
 
<dd>List bundler extensions</dd>
</dl>
<p>enable</p>
<dl> 
 
<dd>Enable a bundler extension</dd>
</dl>
<p>disable</p>
<dl> 
 
<dd>Disable a bundler extension  </dd>
</dl> <h2>OPTIONS</h2>
<p>Only a subset of options are listed here. To see the complete list, run <b>jupyter bundlerextension --help-all</b></p>

<p>--debug</p>
<dl> 
 
<dd>Enable debugging output</dd>
</dl>
<p>--py PACKAGENAME</p>
<dl> 
 
<dd>Enable extensions from a python package</dd>
</dl>
<p>--user</p>
<dl> 
 
<dd>Apply the operation for the current user only</dd>
</dl>
<p>--system</p>
<dl> 
 
<dd>Apply the operation system-wide</dd>
</dl>
