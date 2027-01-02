---
title: "scim-config-agent(1)"
name: "scim-config-agent"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scim-config-agent/"
description: "scim-config-agent – configuration manager for scim"
---

<p>scim-config-agent – configuration manager for scim</p> <h2>SYNOPSIS</h2>
<pre><code>scim-config-agent &lt;option&gt;...</code></pre><h2>DESCRIPTION</h2> <h3>The options are:</h3>
<dl> 
<dt><b>-g</b>, <b>--get</b> key</dt> 
<dd>Get the value of this key.</dd> 
<dt><b>-s</b>, <b>--set</b> key=value</dt> 
<dd>Set the value of this key.</dd> 
<dt><b>-d</b>, <b>--del</b> key</dt> 
<dd>Delete the key and its data from user config file.</dd> 
<dt><b>-t</b>, <b>--type</b> type</dt> 
<dd>The key value type, valid types are: string, int, double, bool, string-list, int-list. The default type is string.</dd> 
<dt><b>-c</b>, <b>--config</b> name</dt> 
<dd>Use specified Config module, use simple module by default. Use &quot;global&quot; instead of a real config module name, if you want to access the global configuration file. (Normally they are /etc/scim/global and ~/.scim/global).</dd> 
<dt><b>--reload</b></dt> 
<dd>Force the running scim to reload configuration.</dd> 
<dt><b>--display</b> display</dt> 
<dd>The display which scim Panel is running on, it's only useful when <b>--reload</b> is used.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd>
</dl>
