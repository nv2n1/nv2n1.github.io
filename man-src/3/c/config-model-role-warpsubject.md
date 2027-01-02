---
title: "Config::Model::Role::WarpSubject(3)"
name: "config-model-role-warpsubject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-role-warpsubject/"
description: "Config::Model::Role::WarpSubject – common methods for a warped element"
---

<p>Config::Model::Role::WarpSubject – common methods for a warped element</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> package Config::Model::SomeStuff;
 use Mouse;
 with Config::Model::Role::WarpSubject</code></pre><h2>DESCRIPTION</h2>
<p>This role enable a configuration element to become a warp master, i.e. a parameter whose value can change the features of the configuration tree (by controlling a warped_node) or the feature of various elements like leaf, hash ...</p>
<p>This roles requires &quot;backup&quot; and &quot;allowed_warp_params&quot; methods.</p> <h2>METHODS</h2> <h3>merge_properties</h3>
<p>Parameters: &quot;( %arguments_to_merge )&quot;</p>
<p>Returns a hash containing a first level merge of the constructor arguments (returned by &quot;backup&quot; method) and the arguments to merge.</p>
<p>The merge is done only at first level where hash ref are merged (not a deep merge), scalar and arrays are clobbered.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
