---
title: "Config::Model::Lister(3)"
name: "config-model-lister"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-lister/"
description: "Config::Model::Lister – List available models and applications"
---

<p>Config::Model::Lister – List available models and applications</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> perl -MConfig::Model::Lister -e'print Config::Model::Lister::models;'
 perl -MConfig::Model::Lister -e'print Config::Model::Lister::applications;'</code></pre><h2>DESCRIPTION</h2>
<p>Small modules to list available models or applications whose config can be edited by cme. This module is designed to be used by bash completion.</p>
<p>All functions accept an optional boolean parameter. When true, only the local &quot;lib&quot; dir is scanned.</p>  <h2>available_models</h2>
<p>Returns an array of 3 hash refs:</p>
<ul> <li>category (system or user or application) =&gt; application list. E.g.  <pre> { system =&gt; [ 'popcon' , 'fstab'] }
    </pre> </li> <li>application name to model information. E.g.  <pre> { 'popcon' =&gt; { model =&gt; 'Popcon', require_config_file =&gt; 1 }
    </pre> </li> <li>application name to model name. E.g.  <pre> { popcon =&gt; 'Popcon' }
    </pre> </li>
</ul> <h2>models</h2>
<p>Returns a string with the list of models.</p> <h2>applications</h2>
<p>Returns a string with the list of editable applications.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
