---
title: "maidag(8)"
name: "maidag"
section: "8"
letter: "m"
url: "/docs/linux/man/8-maidag/"
description: "maidag – the mail delivery agent."
---

<p>maidag &#8211; the mail delivery agent.</p>
<h2>Synopsis</h2>
<p><code>maidag</code> [<i>OPTION</i>&#8230;] [<i>recipient</i>&#8230;]</p>
<h2>Description</h2>
<p>GNU maidag <code>&#8212;</code> the mail delivery agent.</p>
<dl>
<dd>General options</dd>
<dt><code>-d</code>, <code>--daemon</code>[=<i>NUMBER</i>]</dt>
<dd>runs in daemon mode with a maximum of NUMBER children</dd>
<dt><code>--[no-]foreground</code></dt>
<dd>remain in foreground</dd>
<dt><code>-f</code>, <code>-r</code>, <code>--from</code>=<i>EMAIL</i></dt>
<dd>specify the sender&#8217;s name</dd>
<dt><code>-i</code>, <code>--[no-]inetd</code></dt>
<dd>run in inetd mode</dd>
<dt><code>--lmtp</code>[=<i>URL</i>]</dt>
<dd>operate in LMTP mode</dd>
<dt><code>--mda</code></dt>
<dd>force MDA mode even if not started as root</dd>
<dt><code>--stderr</code></dt>
<dd>log to standard error</dd>
<dt><code>--[no-]transcript</code></dt>
<dd>enable session transcript</dd>
<dt><code>--url</code></dt>
<dd>deliver to given URLs</dd>
<dt><code>-x</code>, <code>--debug</code>=<i>FLAGS</i></dt>
<dd>enable debugging</dd>
<dd>Scripting options</dd>
<dt><code>-l</code>, <code>--language</code>=<i>STRING</i></dt>
<dd>define scripting language for the next <code>--script</code> option</dd>
<dt><code>--message-id-header</code>=<i>STRING</i></dt>
<dd>use this header to identify messages when logging Sieve actions</dd>
<dt><code>-s</code>, <code>--script</code>=<i>PATTERN</i></dt>
<dd>set name pattern for user-defined mail filter</dd>
<dd>Global debugging settings</dd>
<dt><code>--debug-level</code>=<i>LEVEL</i></dt>
<dd>set Mailutils debugging level</dd>
<dt> <code>--[no-]debug-line-info</code> show source info with debugging messages</dt>
<dt><code>--log-facility</code>=<i>FACILITY</i></dt>
<dd>output logs to syslog FACILITY</dd>
<dt><code>-M</code>, <code>--mailer</code>=<i>MAILER</i></dt>
<dd>use specified URL as the default mailer</dd>
<dd>Sieve options</dd>
<dt><code>--clear-include-path</code></dt>
<dd>clear Sieve include path</dd>
<dt><code>--clear-library-path</code>, <code>--clearpath</code></dt>
<dd>clear Sieve library path</dd>
<dt><code>-I</code>, <code>--includedir</code>=<i>DIR</i></dt>
<dd>append DIR to the list of directories searched for include files</dd>
<dt><code>-L</code>, <code>--libdir</code>=<i>DIR</i></dt>
<dd>append DIR to the list of directories searched for library files</dd>
<dt><code>--libdir-prefix</code>=<i>DIR</i></dt>
<dd>add DIR to the beginning of the list of directories searched for library files</dd>
<dd>Configuration handling</dd>
<dt><code>--config-file</code>=<i>FILE</i></dt>
<dd>load this configuration file; implies <code>--no-config</code></dd>
<dt><code>--config-lint</code></dt>
<dd>check configuration file syntax and exit</dd>
<dt><code>--config-verbose</code></dt>
<dd>verbosely log parsing of the configuration files</dd>
<dt><code>--no-config</code></dt>
<dd>do not load site and user configuration files</dd>
<dt><code>--no-site-config</code></dt>
<dd>do not load site-wide configuration file</dd>
<dt><code>--no-user-config</code></dt>
<dd>do not load user configuration file</dd>
<dt><code>--set</code>=<i>PARAM=VALUE</i></dt>
<dd>set configuration parameter</dd>
<dd>Informational options</dd>
<dt><code>--config-help</code></dt>
<dd>show configuration file summary</dd>
<dt><code>--show-config-options</code></dt>
<dd>show compilation options</dd>
<dt>-?, <code>--help</code></dt>
<dd>give this help list</dd>
<dt><code>--usage</code></dt>
<dd>give a short usage message</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd>print program version</dd></dl>
<p> Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options. </p>
<p> Debug flags are: g &#8211; guile stack traces t &#8211; sieve trace (MU_SIEVE_DEBUG_TRACE) i &#8211; sieve instructions trace (MU_SIEVE_DEBUG_INSTR) l &#8211; sieve action logs 0-9 &#8211; Set maidag debugging level</p>
<h2>Reporting Bugs</h2>
<p>Report bugs to &lt;bug-mailutils [at] gnu.org&gt;.<br/>
 GNU Mailutils home page: &lt;<a rel="nofollow" href="http://mailutils.org">http://mailutils.org</a>&gt;<br/>
 General help using GNU software: &lt;<a rel="nofollow" href="http://www.gnu.org/gethelp/">http://www.gnu.org/gethelp/</a>&gt;</p>
<h2>Copyright</h2>
<p>Copyright &#169; 2007-2017 Free Software Foundation, inc. License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>See Also</h2>
<p>The complete GNU mailutils documentation is maintained as a Texinfo manual. If the <code>mailutils-doc</code> package is installed, the command</p>
<dl>
<dd><code>info mailutils</code></dd></dl>
<p> should give you access to the complete manual.<br/>
 You can also find this manual online in the GNU mailutils webpage:<br/>
 <a rel="nofollow" href="https://www.gnu.org/software/mailutils/manual/index.html.">https://www.gnu.org/software/mailutils/manual/index.html.</a><br/>
 Please note this manpage was automatically generated by the Debian mailutils packagers. Do not file bugs for its content to the GNU Mailutils upstream authors. </p>
