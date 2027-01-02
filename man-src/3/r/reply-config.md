---
title: "Reply::Config(3)"
name: "reply-config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-config/"
description: "Reply::Config – config loading for Reply"
---

<p>Reply::Config – config loading for Reply</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  use Reply;
  use Reply::Config;
  Reply-&gt;new(config =&gt; Reply::Config-&gt;new(file =&gt; 'something_else'))-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class abstracts out the config file loading, so that other applications can start up Reply shells using similar logic. Reply configuration is specified in an INI format - see Reply for more details.</p> <h2>METHODS</h2> <h3>new(%opts)</h3>
<p>Creates a new config object. Valid options are:</p>
<dl> 
<dt>file</dt> 
<dd>Configuration file to use. If the file is specified by a relative path, it will be relative to the user's home directory, otherwise it will be used as-is.</dd>
</dl> <h3>file</h3>
<p>Returns the absolute path to the config file that is to be used.</p> <h3>data</h3>
<p>Returns the loaded configuration data.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
