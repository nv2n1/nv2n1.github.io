---
title: "Config::Model::TypeConstraints(3)"
name: "config-model-typeconstraints"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-typeconstraints/"
description: "Config::Model::TypeConstraints – Mouse type constraints for Config::Model"
---

<p>Config::Model::TypeConstraints – Mouse type constraints for Config::Model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model::TypeConstraints ;
 has 'some_dir' =&gt; (
    is =&gt; 'ro',
    isa =&gt; 'Config::Model::TypeContraints::Path',
    coerce =&gt; 1
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides type constraints used by Config::Model:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;Config::Model::TypeContraints::Path&quot;. A &quot;Maybe[Path::Tiny]&quot; type. This type can be coerced from &quot;Str&quot; type if &quot;coerce =&gt; 1&quot; is used to construct the attribute.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Config::Model, Mouse::Util::TypeConstraints</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
