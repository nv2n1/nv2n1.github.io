---
title: "luarocks(1)"
name: "luarocks"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luarocks/"
description: "luarocks – module deployment system for Lua"
---

<p><b>luarocks </b>- module deployment system for Lua <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>      luarocks [options] command</code></pre><h2>DESCRIPTION</h2>
<p>LuaRocks is a module deployment system for Lua</p>
<p>Variables from the &quot;variables&quot; table of the configuration file can be overridden with VAR=VALUE assignments.</p>
<p>Options:</p>
<dl> 
<dt><b><b>--from</b>=&lt;server&gt;</b></dt> 
<dd>Fetch rocks/rockspecs from this server (takes priority over config file)</dd> 
<dt><b><b>--only-from</b>=&lt;server&gt;</b></dt> 
<dd>Fetch rocks/rockspecs from this server only (overrides any entries in the config file)</dd> 
<dt><b><b>--to</b>=&lt;tree&gt;</b></dt> 
<dd>Which tree to operate on.</dd>
</dl>
<p>Commands:</p>
<dl> 
<dt><b>build</b></dt> 
<dd>Build/compile a rock.</dd> 
<dt><b>download</b></dt> 
<dd>Download a specific rock file from a rocks server.</dd> 
<dt><b>help</b></dt> 
<dd>Help on commands.</dd> 
<dt><b>install</b></dt> 
<dd>Install a rock.</dd> 
<dt><b>list</b></dt> 
<dd>Lists currently installed rocks.</dd> 
<dt><b>make</b></dt> 
<dd>Compile package in current directory using a rockspec.</dd> 
<dt><b>pack</b></dt> 
<dd>Create a rock, packing sources or binaries.</dd> 
<dt><b>remove</b></dt> 
<dd>Uninstall a rock.</dd> 
<dt><b>search</b></dt> 
<dd>Query the LuaRocks servers.</dd> 
<dt><b>unpack</b></dt> 
<dd>Unpack the contents of a rock.</dd> 
<dt><b>config</b></dt> 
<dd>Query configuration</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>luarocks-admin</b>(1)</p> <h2>FILES</h2>
<p>/etc/<b>luarocks</b>/config.lua</p> <h2>AUTHOR</h2>
<p>Enrico Tassi &lt;gareuselesinge@debian.org&gt;</p>
