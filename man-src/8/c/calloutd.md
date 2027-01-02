---
title: "calloutd(8)"
name: "calloutd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-calloutd/"
description: "calloutd – a call out server"
---

<p>calloutd – a call out server</p> <h2>SYNOPSIS</h2>
<pre><code>calloutd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>calloutd <b>--</b> a call out server</p>
<dl> 
 
<dd>General options</dd>
</dl>
<dl> 
<dt><b>--resolv-conf-file</b>=<i>FILE</i></dt> 
<dd>read resolver configuration from FILE</dd>
<dd>Global debugging settings</dd></dl>
<dl> 
<dt><b>--debug-level</b>=<i>LEVEL</i></dt> 
<dd>set Mailutils debugging level</dd>
</dl>
<p><b>--[no-]debug-line-info</b> show source info with debugging messages</p>
<dl> 
<dt><b>--log-facility</b>=<i>FACILITY</i></dt> 
<dd>output logs to syslog FACILITY</dd>
<dd>Server configuration modifiers</dd></dl>
<dl> 
<dt><b>--foreground</b></dt> 
<dd>stay in foreground</dd> 
<dt><b>-g</b>, <b>--group</b>=<i>NAME</i></dt> 
<dd>retain the supplementary group NAME when switching to user privileges</dd> 
<dt><b>--pidfile</b>=<i>FILE</i></dt> 
<dd>set pidfile name</dd> 
<dt><b>-S</b>, <b>--source-ip</b>=<i>ADDRESS</i></dt> 
<dd>set source address for TCP connections</dd> 
<dt><b>--single-process</b></dt> 
<dd>run in single-process mode</dd> 
<dt><b>--state-directory</b>=<i>DIR</i></dt> 
<dd>set new program state directory</dd> 
<dt><b>-u</b>, <b>--user</b>=<i>NAME</i></dt> 
<dd>switch to this user privileges after startup</dd>
<dd>Logging and debugging options</dd></dl>
<dl> 
<dt><b>-d</b>, <b>--debug</b>=<i>LEVEL</i></dt> 
<dd>set debugging level</dd> 
<dt><b>--log-tag</b>=<i>STRING</i></dt> 
<dd>set the identifier used in syslog messages to STRING</dd> 
<dt><b>--logger</b>=<i>STREAM</i></dt> 
<dd>select logger stream</dd> 
<dt><b>--[no-]source-info</b></dt> 
<dd>debug messages include source information</dd> 
<dt><b>--stderr</b></dt> 
<dd>log to stderr</dd> 
<dt><b>--syslog</b></dt> 
<dd>log to syslog (default)</dd> 
<dt><b>-X</b>, <b>--[no-]transcript</b></dt> 
<dd>enable transcript of SMTP sessions</dd>
<dd>Configuration handling</dd></dl>
<dl> 
<dt><b>--config-file</b>=<i>FILE</i></dt> 
<dd>load this configuration file; implies <b>--no-config</b></dd> 
<dt><b>--config-lint</b></dt> 
<dd>check configuration file syntax and exit</dd> 
<dt><b>--config-verbose</b></dt> 
<dd>verbosely log parsing of the configuration files</dd> 
<dt><b>--no-site-config</b>, <b>--no-config</b></dt> 
<dd>do not load site-wide configuration file</dd> 
<dt><b>--set</b>=<i>PARAM=VALUE</i></dt> 
<dd>set configuration parameter</dd>
<dd>Informational options</dd></dl>
<dl> 
<dt><b>--config-help</b></dt> 
<dd>show configuration file summary</dd> 
<dt><b>--show-config-options</b></dt> 
<dd>show compilation options</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>AUTHOR</h2>
<p>Written by Sergey Poznyakoff.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-mailfromd@gnu.org.ua&gt;. mailfromd home page: &lt;http://www.gnu.org.ua/software/mailfromd&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2023 Sergey Poznyakoff License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>calloutd</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>calloutd</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info calloutd</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
