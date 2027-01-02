---
title: "tirex-master(1)"
name: "tirex-master"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-master/"
description: "tirex-master – tirex master daemon"
---

<p>tirex-master – tirex master daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-master [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run in debug mode. You'll see the actual messages sent and received and other debug messages.</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Run in foreground. E.g. when started from systemd service</dd> 
<dt><b>-c</b>, <b>--config=DIR</b></dt> 
<dd>Use the config directory DIR instead of /etc/tirex.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The tirex master process gets requests for metatiles from mod_tile and other sources, queues them and sends them on to the rendering backends. It has a sophisticated queueing and rendering manager that decides what is to be rendered when.</p>
<p>Unless the --debug option is given, tirex-master will detach from the terminal.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd> 
<dt><i>/etc/tirex/renderer/*.conf</i></dt> 
<dd>The renderer configuration files.</dd> 
<dt><i>/etc/tirex/renderer/*/*.conf</i></dt> 
<dd>The map configuration files.</dd> 
<dt><i>/var/log/tirex/jobs.log</i></dt> 
<dd>Default location for jobs logfile. It contains one line for each metatile rendered.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See the tirex-send manpage for the list of commands you can send to a running tirex-master.</p>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
