---
title: "Config::Model::Value::LayeredInclude(3)"
name: "config-model-value-layeredinclude"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-value-layeredinclude/"
description: "Config::Model::Value::LayeredInclude – Include a sub layer configuration"
---

<p>Config::Model::Value::LayeredInclude – Include a sub layer configuration</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>    # in a model declaration:
    'element' =&gt; [
      'include' =&gt; {
        'class' =&gt; 'Config::Model::Value::LayeredInclude',
        # usual Config::Model::Value parameters
        'type' =&gt; 'leaf',
        'value_type' =&gt; 'uniline',
        'convert' =&gt; 'lc',
        'summary' =&gt; 'Include file for cascaded configuration',
        'description' =&gt; 'To support multiple variants of ...'
      },
    ]</code></pre><h2>DESCRIPTION</h2>
<p>This class inherits from Config::Model::Value. It overrides _store to trigger a refresh of layered value when a value is changed. I.e. changing this value trigger a reload of the referred configuration file which values are used as default value. This class was designed to cope with late multistrap configuration.</p> <h3>CAUTION</h3>
<p>A configuration file can support 2 kinds of include:</p>
<ul> <li>Layered include which sets default values like default values for ssh configuration. These includes are read-only.</li> <li>Real includes like &quot;apache&quot;. In this cases modified configuration items can be written to included files.</li>
</ul>
<p>This class works only with the first type</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
