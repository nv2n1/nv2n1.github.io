---
title: "crm_standby(8)"
name: "crm_standby"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_standby/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_standby &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>crm_standby - Query, enable, or disable standby mode for a node</p>
<p>Nodes in standby mode may not host cluster resources.</p> <h3>Common options:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display this text, then exit</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information, then exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Specify multiple times to increase debug output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only the standby status (if querying)</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-G</b>, <b>--query</b></dt> 
<dd>Query the current value of standby mode (on/off)</dd> 
<dt><b>-v</b>, <b>--update</b>=<i>VALUE</i></dt> 
<dd>Update the value of standby mode (on/off)</dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>Let standby mode use default value</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-N</b>, <b>--node</b>=<i>NODE</i></dt> 
<dd>Operate on the named node instead of the current one</dd> 
<dt><b>-l</b>, <b>--lifetime</b>=<i>VALUE</i></dt> 
<dd>Until when should the setting take effect (valid values: reboot, forever)</dd> 
<dt><b>-i</b>, <b>--id</b>=<i>VALUE</i></dt> 
<dd>(Advanced) XML ID used to identify standby attribute</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
