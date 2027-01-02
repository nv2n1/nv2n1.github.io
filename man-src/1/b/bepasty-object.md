---
title: "bepasty-object(1)"
name: "bepasty-object"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bepasty-object/"
description: "bepasty-object – Manage objects stored by bepasty"
---

<p>bepasty-object - Manage objects stored by bepasty</p> <h2>SYNOPSIS</h2>
<pre><code>bepasty-object [-h] [--config CONFIG] {migrate,purge,consistency,info,set} ... NAME [NAME ...]</code></pre><h2>DESCRIPTION</h2>
<p>bepasty-object operates on objects stored in the bepasty storage.</p>
<p>All commands expect either a <b>--config &lt;configfilename&gt;</b> argument or that the <b>BEPASTY_CONFIG</b> environment variable points to your configuration file.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--config</b><i> CONFIG</i></dt> 
<dd>bepasty configuration file</dd>
</dl><h2>COMMANDS</h2> <h3>migrate</h3>
<p>migrate object to the current metadata schema, in case of a bebasty upgrade.</p>
<p>Run as:</p> 
<pre>bepasty-object migrate '*'
</pre>
<p>Note: the ‘*’ needs to be quoted with single-quotes so the shell does not expand it. it tells the command to operate on all names in the storage (you could also give some specific names instead of ‘*’).</p> <h3>purge</h3>
<p>Purge objects from the database; multiple conditions are ANDed together.</p> <dl> 
<dt><b>-D<b>,</b><b> --dry-run</b></b></dt> 
<dd>do not remove anything, just display what would happen</dd> 
<dt><b>-A</b><i> PURGE_AGE,<b></b></i><b><b> --age</b></b><i><b> PURGE_AGE</b></i></dt> 
<dd>only remove if upload older than PURGE_AGE days</dd> 
<dt><b>-I</b><i> PURGE_INACTIVITY,<b></b></i><b><b> --inactivity</b></b><i><b> PURGE_INACTIVITY</b></i></dt> 
<dd>only remove if latest download older than PURGE_INACTIVITY days</dd> 
<dt><b>-S</b><i> PURGE_SIZE,<b></b></i><b><b> --size</b></b><i><b> PURGE_SIZE</b></i></dt> 
<dd>only remove if file size &gt; PURGE_SIZE MiB</dd> 
<dt><b>-T</b><i> PURGE_TYPE,<b></b></i><b><b> --type</b></b><i><b> PURGE_TYPE</b></i></dt> 
<dd>only remove if file mimetype starts with PURGE_TYPE</dd>
</dl><h3>consistency</h3>
<p>Run consistency checks.</p> <dl> 
<dt><b>-C<b>,</b><b> --compute</b></b></dt> 
<dd>compute missing hashes and write into metadata</dd> 
<dt><b>-F<b>,</b><b> --fix</b></b></dt> 
<dd>write computed hash/size into metadata</dd> 
<dt><b>-R<b>,</b><b> --remove</b></b></dt> 
<dd>remove files with inconsistent hash/size</dd>
</dl><h3>info</h3>
<p>Display information about objects.</p> <h3>set</h3>
<p>Set flags on objects.</p>
<p>-L, --lock -l, --unlock -C, --incomplete -c, --complete</p> <h2>ENVIRONMENT</h2> <dl> 
<dt><b>BEPASTY_CONFIG</b></dt> 
<dd>Absolute path to a bepasty configuration file</dd>
</dl><h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd>Bepasty documentation &lt;https://bepasty-server.readthedocs.io/en/latest/&gt;</dd>
</dl>
