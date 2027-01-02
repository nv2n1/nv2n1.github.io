---
title: "mailfromd(8)"
name: "mailfromd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mailfromd/"
description: "mailfromd – a general-purpose mail filtering daemon"
---

<p>mailfromd – a general-purpose mail filtering daemon</p> <h2>SYNOPSIS</h2>
<pre><code>mailfromd [OPTION...] [var=value...][SCRIPT]</code></pre><h2>DESCRIPTION</h2>
<p>mailfromd <b>--</b> a general purpose milter daemon</p>
<dl> 
 
<dd>Operation modifiers</dd>
</dl>
<dl> 
<dt><b>--daemon</b></dt> 
<dd>run in daemon mode (default)</dd> 
<dt><b>-E</b></dt> 
<dd>preprocess source files and exit</dd>
</dl>
<p><b>--lint</b>, <b>--syntax-check</b> check syntax and exit</p>
<dl> 
<dt><b>--run</b>[=<i>FUNC</i>]</dt> 
<dd>run script and execute function FUNC (&quot;main&quot; if not given)</dd> 
<dt><b>--show-defaults</b></dt> 
<dd>show compilation defaults</dd> 
<dt><b>-t</b>, <b>--test</b>[=<i>HANDLER</i>]</dt> 
<dd>run in test mode</dd>
<dd>General options</dd></dl>
<dl> 
<dt><b>--callout-socket</b>=<i>STRING</i></dt> 
<dd>set callout socket</dd> 
<dt><b>--echo</b>[=<i>FILE</i>]</dt> 
<dd>divert output of the &quot;echo&quot; instruction to FILE</dd> 
<dt><b>-I</b>, <b>--include-path</b>=<i>DIR</i></dt> 
<dd>add the directory DIR to the list of directories to be searched for header files</dd> 
<dt><b>--mtasim</b></dt> 
<dd>run in mtasim compatibility mode</dd> 
<dt><b>-O</b>, <b>--optimize</b>[=<i>LEVEL</i>]</dt> 
<dd>set code optimization level</dd> 
<dt><b>-P</b>, <b>--module-path</b>=<i>DIR</i></dt> 
<dd>add the directory DIR to the list of directories to be searched for MFL module files</dd> 
<dt><b>-p</b>, <b>--port</b>, <b>--milter-socket</b>=<i>STRING</i></dt> 
<dd>set communication socket</dd> 
<dt><b>--relayed-domain-file</b>=<i>FILE</i></dt> 
<dd>read relayed domains from FILE</dd> 
<dt><b>--resolv-conf-file</b>=<i>FILE</i></dt> 
<dd>read resolver configuration from FILE</dd> 
<dt><b>-v</b>, <b>--variable</b>=<i>VAR=VALUE</i></dt> 
<dd>assign VALUE to VAR</dd>
<dd>Preprocessor options</dd></dl>
<dl> 
<dt><b>-D</b>, <b>--define=NAME</b>[=<i>VALUE</i>]</dt> 
<dd>define a preprocessor symbol NAME as having VALUE, or empty</dd> 
<dt><b>--no-preprocessor</b></dt> 
<dd>disable the use of external preprocessor</dd> 
<dt><b>--preprocessor</b>[=<i>COMMAND</i>]</dt> 
<dd>use command as external preprocessor</dd> 
<dt><b>-U</b>, <b>--undefine</b>=<i>NAME</i></dt> 
<dd>undefine a preprocessor symbol NAME</dd>
<dd>Timeout control</dd></dl>
<dl> 
<dt><b>--milter-timeout</b>=<i>TIME</i></dt> 
<dd>set MTA connection timeout</dd>
<dd>Informational and debugging options</dd></dl>
<dl> 
<dt><b>--dump-code</b></dt> 
<dd>dump disassembled code</dd> 
<dt><b>--dump-grammar-trace</b></dt> 
<dd>dump grammar traces</dd> 
<dt><b>--dump-lex-trace</b></dt> 
<dd>dump lexical analyzer traces</dd> 
<dt><b>--dump-macros</b></dt> 
<dd>show used Sendmail macros</dd> 
<dt><b>--dump-tree</b></dt> 
<dd>dump parser tree</dd> 
<dt><b>--gacopyz-log</b>=<i>LEVEL</i></dt> 
<dd>set Gacopyz log level</dd> 
<dt><b>--[no-]location-column</b> print location column numbers in compiler</dt> 
<dd>diagnostics messages</dd> 
<dt><b>--[no-]stack-trace</b></dt> 
<dd>enable stack traces on runtime errors</dd> 
<dt><b>--[no-]trace</b></dt> 
<dd>trace executed actions</dd> 
<dt><b>--trace-program</b>[=<i>MODULES</i>]</dt> 
<dd>enable filter program tracing</dd> 
<dt><b>--xref</b>, <b>--dump-xref</b></dt> 
<dd>produce a cross-reference listing</dd>
<dd>Global debugging settings</dd></dl>
<dl> 
<dt><b>--debug-level</b>=<i>LEVEL</i></dt> 
<dd>set Mailutils debugging level</dd>
</dl>
<p><b>--[no-]debug-line-info</b> show source info with debugging messages</p>
<dl> 
<dt><b>--log-facility</b>=<i>FACILITY</i></dt> 
<dd>output logs to syslog FACILITY</dd> 
<dt><b>-M</b>, <b>--mailer</b>=<i>MAILER</i></dt> 
<dd>use specified URL as the default mailer</dd>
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
<p>The full documentation for <b>mailfromd</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>mailfromd</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info mailfromd</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
