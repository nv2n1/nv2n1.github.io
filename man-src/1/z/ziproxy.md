---
title: "ziproxy(1)"
name: "ziproxy"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ziproxy/"
description: "ziproxy – a compressing HTTP proxy server"
---

<p>ziproxy – a compressing HTTP proxy server</p> <h2>SYNOPSIS</h2>
<pre><code>ziproxy &lt;-d|-i|-k&gt; [-c config_file] [-u user_name] [-g group_name] [-p pid_filename] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>ziproxy</b> is a forwarding, non-caching and compressing HTTP proxy server. Basically it squeezes images by converting them to lower quality JPEGs and compresses (gzip) HTML and other text-like data.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-d</b>, <b>--daemon-mode</b></dt> 
<dd>Used when running in standalone mode.</dd> 
<dt><b>-i</b>, <b>--inetd-mode</b></dt> 
<dd>Used when running from inetd or xinetd.</dd> 
<dt><b>-k</b>, <b>--stop-daemon</b></dt> 
<dd>Stops daemon.</dd> 
<dt><b>-c</b>, <b>--config-file</b> config_file</dt> 
<dd>Full path to ziproxy.conf file (instead of default one).</dd> 
<dt><b>-u</b>, <b>--user</b> user_name</dt> 
<dd>Run daemon as the specified user. If unspecified and user_name is specified, uses user_name's group.</dd> 
<dt><b>-g</b>, <b>--group</b> group_name</dt> 
<dd>Run daemon as the specified group.</dd> 
<dt><b>-p</b>, <b>--pid-file</b> pid_filename</dt> 
<dd>Use the specified PID file for daemon control.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display summarized help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ziproxylogtool(1)</b></p> <h2>AUTHOR</h2>
<p>ziproxy was written by Juraj Variny and Daniel Mealha Cabrita.</p>
<p>This manual page was written by Marcos Talau &lt;marcostalau@gmail.com&gt;.</p>
