---
title: "Munin::Node::Configure::History(3)"
name: "munin-node-configure-history"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-configure-history/"
description: "Munin::Node::Configure::History – Filtering plugins based on the version of Munin they were first distributed with."
---

<p>Munin::Node::Configure::History – Filtering plugins based on the version of Munin they were first distributed with.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $plugin = Munin::Node::Configure::History-&gt;new(
      newer        =&gt; '1.3.3',
      history_file =&gt; 'plugins/plugins.history',
  );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new(%args)</b></dt> 
<dd>Constructor. <p>The 'history_file' argument is required, and should be the path to the plugin history file. The 'newer' argument is optional, and should be the version of the release before which plugins should be ignored.</p> </dd> 
<dt><b>load()</b></dt> 
<dd>Loads the plugin history from history_file. Dies if 'newer' didn't match a valid release, or the file wasn't readable.</dd> 
<dt><b>too_old($plugin)</b></dt> 
<dd>Takes a Munin::Node::Configure::Plugin object. Returns false unless the plugin should be ignored, true otherwise (ie. if 'newer' wasn't set, the plugin is user-contributed, etc).</dd>
</dl>
