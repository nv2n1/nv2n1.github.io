---
title: "Config::Model::Utils::GenClassPod(3)"
name: "config-model-utils-genclasspod"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-utils-genclasspod/"
description: "Config::Model::Utils::GenClassPod – generate pod documentation from configuration models"
---

<p>Config::Model::Utils::GenClassPod – generate pod documentation from configuration models</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model::Utils::GenClassPod;
 gen_class_pod;
 # or
 gen_class_pod('Foo','Bar',...)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a single exported function: &quot;gen_class_pod&quot;.</p>
<p>This function scans &quot;./lib/Config/Model/models/*.d&quot; and generate pod documentation for each file found there using Config::Model::generate_doc</p>
<p>You can also pass one or more class names. &quot;gen_class_pod&quot; writes the documentation for each passed class and all other classes used by the passed classes.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
