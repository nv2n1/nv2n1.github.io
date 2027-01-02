---
title: "Config::Model::Backend::OpenSsh::Ssh(3)"
name: "config-model-backend-openssh-ssh"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-openssh-ssh/"
description: "Config::Model::Backend::OpenSsh::Ssh – Backend for ssh configuration files"
---

<p>Config::Model::Backend::OpenSsh::Ssh – Backend for ssh configuration files</p> <h2>VERSION</h2>
<p>version 2.10.2.1</p> <h2>SYNOPSIS</h2>
<pre><code>None</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a backend to read and write ssh client configuration files.</p> <h2>STOP</h2>
<p>The documentation provides details on the module used to read and write OpenSsh configuration files. These details are not needed for the basic usages explained in Config::Model::OpenSsh.</p> <h2>Methods</h2>
<p>These read/write functions are part of &quot;OpenSsh::Ssh&quot; read/write backend. They are declared in Ssh configuration model and are called back when needed to read and write the configuration file.</p> <h3>read (object =&gt; &lt;ssh_root&gt;, config_dir =&gt; ...)</h3>
<p>Reads <i>ssh_config</i> in &quot;config_dir&quot; and load the data in the &quot;ssh_root&quot; configuration tree.</p> <h3>write (object =&gt; &lt;ssh_root&gt;, config_dir =&gt; ...)</h3>
<p>Write <i>ssh_config</i> in &quot;config_dir&quot; from the data stored in &quot;ssh_root&quot; configuration tree.</p> <h2>SEE ALSO</h2>
<p>cme, Config::Model, Config::Model::OpenSsh</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2008-2025 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
