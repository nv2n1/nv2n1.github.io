---
title: "manderlbot(1)"
name: "manderlbot"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manderlbot/"
description: "manderlbot – An erlang IRC bot"
---

<p>manderlbot – An erlang IRC bot</p> <h2>SYNOPSIS</h2>
<pre><code>manderlbot [ -c configuration file ] [ -f log file ] [ -l log level ] [ start|stop|restart|status ]</code></pre><h2>DESCRIPTION</h2>
<p><b>manderlbot</b> is an irc bot aimed at saying idioties or doing some little searches on the internet. It is not an eggdrop bot.</p>
<p>The default config file can be found in <i>/etc/manderlbot/config.xml</i>. It can includes some fortune files, wich you can provide in the same directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>specifies the configuration file to use.</dd> 
<dt><b>-f</b></dt> 
<dd>specifies the log file to use.</dd> 
<dt><b>-l</b></dt> 
<dd>specifies the log_level from wich you want manderlbot to log in the log_file. You can specify one of the following entries : <b>emerg</b> <b>alert</b> <b>crit</b> <b>error</b> <b>warn</b> <b>notice</b> <b>info</b> <b>debug</b></dd>
</dl> <h2>BUGS</h2>
<p>There should be none... :)</p> <h2>AUTHORS</h2>
<p><b>manderlbot</b> was written by Dimitri Fontaine &lt;dim@tuxfamily.org&gt; and Nicolas Niclausse &lt;nico@niclux.org&gt;. It is based on a earlier version made by Mickael Rémond and Thierry Mallard.</p>
