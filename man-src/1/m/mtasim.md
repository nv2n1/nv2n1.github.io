---
title: "mtasim(1)"
name: "mtasim"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtasim/"
description: "mtasim – MTA simulator for mailfromd"
---

<p>mtasim – MTA simulator for mailfromd</p> <h2>SYNOPSIS</h2>
<pre><code>mtasim [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>mtasim <b>--</b> MTA simulator for mailfromd</p>
<dl> 
 
<dd>Mode selection</dd>
</dl>
<dl> 
<dt><b>-b</b> MODE</dt> 
<dd>set MTA mode (<b>-bd</b> or <b>-bs</b>)</dd> 
<dt><b>--daemon</b></dt> 
<dd>run as daemon (same as <b>-bd</b>)</dd> 
<dt><b>-g</b>, <b>--group</b>=<i>NAME</i></dt> 
<dd>retain the supplementary group NAME when switching to user privileges</dd> 
<dt><b>--stdio</b></dt> 
<dd>use the SMTP protocol on standard input and output (same as <b>-bs</b>)</dd> 
<dt><b>-u</b>, <b>--user</b>=<i>NAME</i></dt> 
<dd>run with this user privileges</dd>
<dd>Operation modifiers</dd></dl>
<dl> 
<dt><b>--body-chunk</b>=<i>NUMBER</i></dt> 
<dd>set the body chunk for xxfi_body calls</dd> 
<dt><b>-D</b>, <b>--define</b>=<i>MACRO=VALUE</i></dt> 
<dd>define Sendmail macro</dd> 
<dt><b>--[no-]interactive</b></dt> 
<dd>interactive mode</dd> 
<dt><b>--milter-actions</b>=<i>BITMASK</i></dt> 
<dd>force the given Milter actions</dd>
</dl>
<p><b>--milter-proto</b>=<i>BITMASK</i> set Milter protocol capabilities</p>
<dl> 
<dt><b>--milter-timeout</b>=<i>F=V[</i>,F=V...]</dt> 
<dd>set milter timeouts</dd> 
<dt><b>--milter-version</b>=<i>VER</i></dt> 
<dd>force using the given Milter protocol version number</dd> 
<dt><b>--prompt</b>=<i>STRING</i></dt> 
<dd>set readline prompt</dd> 
<dt><b>--sender-sockaddr</b>=<i>FAMILY[</i>,HOSTNAME,ADDRESS[,PORT]]</dt> 
<dd>set sender socket address</dd> 
<dt><b>--[no-]statedir</b></dt> 
<dd>pass temporary directory to mailfromd as its state dir (with <b>-Xauto</b>)</dd> 
<dt><b>-X</b>, <b>--port</b>=<i>PORT</i></dt> 
<dd>communicate with Milter PORT</dd>
<dd>Debugging and tracing</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--[no-]append</b></dt> 
<dd>append to the trace file</dd> 
<dt><b>--gacopyz-log</b>=<i>LEVEL</i></dt> 
<dd>set Gacopyz log level</dd> 
<dt><b>--trace-file</b>=<i>FILE</i></dt> 
<dd>set name of the trace file</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity level</dd>
<dd>Informational options</dd></dl>
<dl> 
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
<p>The full documentation for <b>mtasim</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>mtasim</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info mtasim</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
