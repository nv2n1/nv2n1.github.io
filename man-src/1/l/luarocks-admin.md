---
title: "luarocks-admin(1)"
name: "luarocks-admin"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luarocks-admin/"
description: "luarocks-admin – LuaRocks repository administration interface"
---

<p><b>luarocks-admin </b>- LuaRocks repository administration interface <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>      luarocks-admin [options] command</code></pre><h2>DESCRIPTION</h2>
<p>LuaRocks repository administration interface</p>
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
<dt><b>add</b></dt> 
<dd>Add a rock or rockspec to a rocks server.</dd> 
<dt><b>help</b></dt> 
<dd>Help on commands.</dd> 
<dt><b>make_manifest</b></dt> 
<dd>Compile a manifest file for a repository.</dd> 
<dt><b>refresh_cache</b></dt> 
<dd>Refresh local cache of a remote rocks server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>luarocks</b>(1)</p> <h2>FILES</h2>
<p>/etc/luarocks/config.lua</p> <h2>AUTHOR</h2>
<p>Enrico Tassi &lt;gareuselesinge@debian.org&gt;</p>
