---
title: "Config::Model::Backend::Systemd(3)"
name: "config-model-backend-systemd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-systemd/"
description: "Config::Model::Backend::Systemd – R/W backend for systemd configurations files"
---

<p>Config::Model::Backend::Systemd – R/W backend for systemd configurations files</p> <h2>VERSION</h2>
<p>version 0.260.1</p> <h2>SYNOPSIS</h2>
<pre><code> # in systemd model
 rw_config =&gt; {
     'backend' =&gt; 'Systemd'
 }</code></pre><h2>DESCRIPTION</h2>
<p>Config::Model::Backend::Systemd provides a plugin class to enable Config::Model to read and write systemd configuration files. This class inherits Config::Model::Backend::Any is designed to be used by Config::Model::BackendMgr.</p> <h2>Methods</h2> <h3>read</h3>
<p>This method scans systemd default directory and systemd config directory to create all units in Config::Model tree. The actual configuration parameters are read by Config::Model::Backend::Systemd::Unit.</p> <h3>write</h3>
<p>This method is a bit of a misnomer. It deletes configuration files of deleted service.</p>
<p>The actual configuration parameters are written by Config::Model::Backend::Systemd::Unit.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2008-2025 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
