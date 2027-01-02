---
title: "Config::Model::Backend::Systemd::Layers(3)"
name: "config-model-backend-systemd-layers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-systemd-layers/"
description: "Config::Model::Backend::Systemd::Layers – Role that provides Systemd default directories"
---

<p>Config::Model::Backend::Systemd::Layers – Role that provides Systemd default directories</p> <h2>VERSION</h2>
<p>version 0.260.1</p> <h2>SYNOPSIS</h2>
<pre><code> package Config::Model::Backend::Systemd ;
 extends 'Config::Model::Backend::Any';
 with 'Config::Model::Backend::Systemd::Layers';</code></pre><h2>DESCRIPTION</h2>
<p>Small role to provide Systemd default directories (user or system) to Config::Model::Backend::Systemd and Config::Model::Backend::Systemd::Unit.</p> <h2>Methods</h2> <h3>default_directories</h3>
<p>Returns a list of default directory, depending on the application used (either &quot;systemd&quot; or &quot;systemd-user&quot;.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2008-2025 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
