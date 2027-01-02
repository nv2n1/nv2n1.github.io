---
title: "tirex-backend-manager(1)"
name: "tirex-backend-manager"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-backend-manager/"
description: "tirex-backend-manager – manages Tirex rendering backend workers"
---

<p>tirex-backend-manager – manages Tirex rendering backend workers</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-backend-manager [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run in debug mode, and pass on the debug flag to workers</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Run in foreground. E.g. when started from systemd service</dd> 
<dt><b>--config=DIR</b></dt> 
<dd>Use the DIR config directory instead of /etc/tirex.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The backend manager starts and monitors as many backend workers as given in the configuration. The backend processes do the actual rendering of tiles.</p>
<p>The backend manager expects each worker process to send an &quot;alive&quot; message in regular intervals, and will kill the process if it does not do so in time.</p>
<p>The backend manager does not handle render requests in any way; these are read directly from a local UDP socket by the individual backend processes.</p>
<p>If the backend manager receives a HUP signal, it will relay this signal to all backends, causing them to exit after completing their current request. It will reload the renderer and map configuration and re-start all workers with the new configuration.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd> 
<dt><i>/etc/tirex/renderer/*.conf</i></dt> 
<dd>Configuration files for renderers</dd> 
<dt><i>/etc/tirex/renderer/*/*.conf</i></dt> 
<dd>Map configurations</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The backend manager logs to the <i>daemon</i> syslog facility unless configured otherwise. In debug mode, logging is also copied to stderr.</p> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
