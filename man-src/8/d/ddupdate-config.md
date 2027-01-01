---
title: "ddupdate-config(8)"
name: "ddupdate-config"
section: "8"
letter: "d"
url: "/docs/linux/man/8-ddupdate-config/"
description: "dddupdate-config – ddupdate configuration file setup tool."
---

<p><b>dddupdate-config</b> - ddupdate configuration file setup tool.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dddupdate-config</code></pre><h2>DESCRIPTION</h2>
<p>A simple configuration script for <b>ddupdate</b>. Script provides a way to define address-plugin, service-plugin and hostname in an interactive way.</p>
<p>The set of available plugins loaded depends on environment variables. See PLUGIN LOADING in <b><a href="/docs/linux/man/8-ddupdate/">ddupdate</a>(8)</b>.</p>
 <h2>BUGS</h2>
<p>Passwords given to ddupdate must use printable characters which does not require escaping. This is partly a limitation in the script code, partly due to the python netrc module capabilities.</p>
<p>Does not support configuration of more advanced features like ipv6 and non-standard address-plugins beyond <i>web-default-ip</i> and <i>default-if</i>.</p>

 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/8-ddupdate/">ddupdate</a>(8)</b></dt> 

</dl>
