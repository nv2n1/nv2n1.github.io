---
title: "Munin::Node::Configure::PluginList(3)"
name: "munin-node-configure-pluginlist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-configure-pluginlist/"
description: "Munin::Node::Configure::PluginList – Loading and listing a collection of plugins"
---

<p>Munin::Node::Configure::PluginList – Loading and listing a collection of plugins</p> <h2>SYNOPSIS</h2>
<pre><code>  my $plugins = Munin::Node::Configure::PluginList-&gt;new(
        libdir     =&gt; '/usr/share/munin/plugins/',
        servicedir =&gt; '/etc/munin/plugins/',
  );
  $plugins-&gt;load('auto');
  foreach my $plugin ($plugins-&gt;list) {
        # do something to each 'auto' plugin in turn
  }</code></pre><h2>SUBROUTINES</h2>
<dl> 
<dt><b>new(%args)</b></dt> 
<dd>Constructor. <p>Required arguments are 'libdir' and 'servicedir', which are the plugin library and service directory, respectively.</p> </dd> 
<dt><b>load(@families)</b></dt> 
<dd>Finds all the plugins in 'libdir' that are in any of @families, and any instances of these plugins in 'servicedir'.</dd> 
<dt><b>list()</b></dt> 
<dd>Returns a list of Munin::Node::Configure::Plugin objects currently loaded, sorted alphabetically by name.</dd> 
<dt><b>names()</b></dt> 
<dd>Returns the names of the currently-loaded plugins.</dd>
</dl>
