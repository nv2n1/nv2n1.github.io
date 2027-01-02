---
title: "jupyter-serverextension(1)"
name: "jupyter-serverextension"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter-serverextension/"
description: "jupyter-serverextension – Manage Jupyter Notebook server-side extensions"
---

<p>jupyter-serverextension – Manage Jupyter Notebook server-side extensions</p>
 <h2>SYNOPSIS</h2>
<pre><code>jupyter serverextension [subcommand] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Enables and disables server-side extensions for the jupyter notebook.</p>
 <h2>SUBCOMMANDS</h2>
<p>list</p>
<dl> 
 
<dd>List server extensions</dd>
</dl>
<p>enable</p>
<dl> 
 
<dd>Enable a server extension</dd>
</dl>
<p>disable</p>
<dl> 
 
<dd>Disable a server extension  </dd>
</dl> <h2>OPTIONS</h2>
<p>Only a subset of options are listed here. To see the complete list, run <b>jupyter serverextension --help-all</b></p>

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
