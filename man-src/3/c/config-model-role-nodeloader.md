---
title: "Config::Model::Role::NodeLoader(3)"
name: "config-model-role-nodeloader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-role-nodeloader/"
description: "Config::Model::Role::NodeLoader – Load Node element in configuration tree"
---

<p>Config::Model::Role::NodeLoader – Load Node element in configuration tree</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> $self-&gt;load_node( config_class_name =&gt; "...", %other_args);</code></pre><h2>DESCRIPTION</h2>
<p>Role used to load a node element using Config::Model::Node (default behavior).</p>
<p>If the config class overrides the default implementation, ( &quot;class&quot; parameter ), the override class is loaded and used to create the node.</p> <h2>METHODS</h2> <h3>load_node</h3>
<p>Creates a node object using all the named parameters passed to load_node. One of these parameter must be &quot;config_class_name&quot;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
