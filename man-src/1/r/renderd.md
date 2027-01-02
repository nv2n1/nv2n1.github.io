---
title: "renderd(1)"
name: "renderd"
section: "1"
letter: "r"
url: "/docs/linux/man/1-renderd/"
description: "renderd – Rendering daemon for rendering OpenStreetMap tiles."
---

<p>renderd – Rendering daemon for rendering OpenStreetMap tiles.</p>
 <h2>SYNOPSIS</h2>
<pre><code>renderd [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>renderd</b> command.</p>
<p><b>renderd</b> is a rendering daemon for map tiles with the mapnik library. It receives render requests on a socket. Renderd queues requests in a number of different queues to manage load while rendering the requests with the mapnik library. By default renderd will start as a daemon. It will log information in the syslog.</p> <h2>OPTIONS</h2>
<p>This programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-f</b>|--foreground</dt> 
<dd>Run renderd in the foreground for debugging purposes.</dd> 
<dt><b>-c</b>|--config</dt> 
<dd>Set the location of the config file used to configure the various parameters of renderd, like the mapnik style sheet. The default is /etc/renderd.conf</dd> 
<dt><b>-s</b>|--slave</dt> 
<dd>Renderd can be used in a distributed fashion across multiple rendering servers. The master renderd handles queuing and passes requests to the slaves. This parameter specifies which of the slave sections of renderd.conf applies to this instance of renderd. The default is to use the master section</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Print out a help text for renderd</dd> 
<dt><b>-V</b>|--version</dt> 
<dd>Print out the version number for renderd</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>renderd.conf(5)</b></p>
 <h2>AUTHOR</h2>
<p>renderd was written by Jon Burgess, and other OpenStreetMap project members.</p>
<p>This manual page was written by OpenStreetMap authors.</p>
