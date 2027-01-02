---
title: "Config::Model::Role::WarpMaster(3)"
name: "config-model-role-warpmaster"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-role-warpmaster/"
description: "Config::Model::Role::WarpMaster – register and trigger a warped element"
---

<p>Config::Model::Role::WarpMaster – register and trigger a warped element</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> package Config::Model::SomeStuff;
 use Mouse;
 with Config::Model::Role::WarpMaster</code></pre><h2>DESCRIPTION</h2>
<p>This role enable a configuration element to become a warp master, i.e. a parameter whose value can change the features of the configuration tree (by controlling a warped_node) or the feature of various elements like leaf, hash ...</p> <h2>METHODS</h2> <h3>register</h3>
<p>Parameters: &quot;( $warped_object, warper_name )&quot;</p>
<p>Register a new warped object. Called by an element which has a &quot;warp&quot; parameter. This method is calling on the object pointed by &quot;follow&quot; value.</p> <h3>unregister</h3>
<p>Parameters: &quot;( warper_name )&quot;</p>
<p>Remove a warped object from the object controlled by this warp master.</p> <h3>trigger_warp</h3>
<p>Parameters: &quot;( value, stringified_value )&quot;</p>
<p>Called by the object using this role when the value held by this object is changed (i.e. something like store was called). The passed value can be a plain scalar (from a value object) or a hash (from a check_list object). The stringified_value is a string shown in debug log.</p>
<p>-head2 has_warped_slaves</p>
<p>Return the number of object controlled by this master.</p> <h3>get_warped_slaves</h3>
<p>Return a list of object controlled by this master.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
