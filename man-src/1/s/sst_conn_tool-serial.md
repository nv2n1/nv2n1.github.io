---
title: "sst_conn_tool.serial(1)"
name: "sst_conn_tool-serial"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sst_conn_tool-serial/"
description: "sst_conn_tool.serial – ADIOS2 utility"
---

<p>sst_conn_tool.serial – ADIOS2 utility</p> <h2>SYNOPSIS</h2>
<pre><code>sst_conn_tool { -l | -c } [options]</code></pre><h2>DESCRIPTION</h2>
<p>sst_conn_tool - Diagnostics for ADIOS2/SST connections</p>
<dl> 
<dt><b>-l</b>,--listen</dt> 
<dd>Display connection parameters and wait for an SST connection (default)</dd>
</dl>
<p><b>-c</b>,--connect Attempt a connection to an already-running instance of sst_conn_tool</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>,--info</dt> 
<dd>Display additional networking information for this host</dd> 
<dt><b>-f</b>,--file</dt> 
<dd>Use file-based contact info sharing (default), SST contact file created in the current directory</dd> 
<dt><b>-s</b>,--screen</dt> 
<dd>Use screen-based contact info sharing, SST contact info displayed/entered via terminal</dd> 
<dt><b>-h</b>,--help</dt> 
<dd>Display this message</dd>
</dl>
