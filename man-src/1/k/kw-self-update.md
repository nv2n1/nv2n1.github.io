---
title: "kw-self-update(1)"
name: "kw-self-update"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-self-update/"
description: "kw-self-update – kw self-update mechanism -"
---

<p>kw-self-update - kw self-update mechanism -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (u | self-update) [--verbose]
kw (u | self-update) [(-u | --unstable)] [--verbose]
kw (u | self-update) [(-h | --help)]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kw self-update</i> feature facilitates the process of updating kw.</p>
<p>By just running <i>kw self-update</i>, the user can update <i>kw</i> based on the master or unstable branch in a simple way.</p>
<p>By default, <i>kw self-update</i> updates <i>kw</i> based on the master branch. If the user wants to update based on the unstable branch, the <i>--unstable</i> option should be used.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-u, --unstable:</b></dt> 
<dd>Update kw based on the unstable branch</dd> 
<dt><b>--help:</b></dt> 
<dd>Show this man page</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>Updating based on the master branch:</p> 
<pre>kw self-update
</pre>
<p>Updating based on the unstable branch:</p> 
<pre>kw self-update --unstable
</pre>
