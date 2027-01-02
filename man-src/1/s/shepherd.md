---
title: "shepherd(1)"
name: "shepherd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shepherd/"
description: "shepherd – Service manager for the GNU system"
---

<p>shepherd – Service manager for the GNU system</p> <h2>DESCRIPTION</h2>
<p>shepherd [OPTIONS...] This is a service manager for Unix and GNU.</p>
<dl> 
<dt><b>--syslog</b>[=<i>FILE</i>]</dt> 
<dd>log to the system log (syslog) at FILE or <i>/dev/log</i></dd> 
<dt><b>-s</b>, <b>--socket</b>=<i>FILE</i></dt> 
<dd>get commands from socket FILE</dd> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>read configuration from FILE</dd> 
<dt><b>--pid</b>[=<i>FILE</i>]</dt> 
<dd>when ready, write PID to FILE or stdout</dd> 
<dt><b>-l</b>, <b>--logfile</b>=<i>FILE</i></dt> 
<dd>log actions in FILE</dd> 
<dt><b>-I</b>, <b>--insecure</b></dt> 
<dd>don't ensure that the setup is secure</dd> 
<dt><b>-S</b>, <b>--silent</b></dt> 
<dd>don't do output to stdout</dd> 
<dt><b>--quiet</b></dt> 
<dd>synonym for <b>--silent</b></dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--usage</b></dt> 
<dd>display short usage message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional to the corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://codeberg.org/shepherd/shepherd/issues . <br/> GNU Shepherd general home page: &lt;https://shepherding.services&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 the Shepherd authors License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shepherd</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shepherd</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shepherd</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
