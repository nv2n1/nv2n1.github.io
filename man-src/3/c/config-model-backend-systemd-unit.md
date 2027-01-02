---
title: "Config::Model::Backend::Systemd::Unit(3)"
name: "config-model-backend-systemd-unit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-systemd-unit/"
description: "Config::Model::Backend::Systemd::Unit – R/W backend for systemd unit files"
---

<p>Config::Model::Backend::Systemd::Unit – R/W backend for systemd unit files</p> <h2>VERSION</h2>
<p>version 0.260.1</p> <h2>SYNOPSIS</h2>
<pre><code> # in systemd service or socket model
 rw_config =&gt; {
     'auto_create' =&gt; '1',
     'auto_delete' =&gt; '1',
     'backend' =&gt; 'Systemd::Unit',
     'file' =&gt; '&amp;index.service'
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Config::Model::Backend::Systemd::Unit&quot; provides a plugin class to enable Config::Model to read and write systemd configuration files. This class inherits Config::Model::Backend::IniFile is designed to be used by Config::Model::BackendMgr.</p> <h2>Methods</h2> <h3>read</h3>
<p>This method read config data from systemd default file to get default values and read config data.</p> <h3>write</h3>
<p>This method write systemd configuration data.</p>
<p>When the service is disabled, the target configuration file is replaced by a link to &quot;/dev/null&quot;.</p> <h2>LIMITATIONS</h2>
<p>Unit backend cannot read or write arbitrary files in &quot;/etc/systemd/system/unit.type.d/&quot; and &quot; ~/.config/systemd/user/unit.type.d/*.conf&quot;.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2008-2025 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
