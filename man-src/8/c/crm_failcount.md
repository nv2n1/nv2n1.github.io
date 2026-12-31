---
title: "crm_failcount(8)"
name: "crm_failcount"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_failcount/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_failcount &lt;command&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>crm_failcount - Query or delete resource fail counts</p> <h3>Common options:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display this text, then exit</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information, then exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Specify multiple times to increase debug output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only the value (if querying)</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-G</b>, <b>--query</b></dt> 
<dd>Query the current value of the resource's fail count</dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>Delete resource's recorded failures</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-r</b>, <b>--resource</b>=<i>value</i></dt> 
<dd>Name of the resource to use (required)</dd> 
<dt><b>-n</b>, <b>--operation</b>=<i>value</i></dt> 
<dd>Name of operation to use (instead of all operations)</dd> 
<dt><b>-I</b>, <b>--interval</b>=<i>value</i></dt> 
<dd>If operation is specified, its interval</dd> 
<dt><b>-N</b>, <b>--node</b>=<i>value</i></dt> 
<dd>Use failcount on named node (instead of local node)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
