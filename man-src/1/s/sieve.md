---

title: "sieve(1)"
name: "sieve"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sieve/"
description: "sieve – a mail filtering tool."
---

<p>sieve – a mail filtering tool.</p> <h2>SYNOPSIS</h2>
<pre><code>sieve [OPTION...] SCRIPT</code></pre><h2>DESCRIPTION</h2>
<p>GNU sieve <b>--</b> a mail filtering tool.</p>
<dl> 
<dt><b>-c</b>, <b>--[no-]compile-only</b></dt> 
<dd>compile script and exit</dd> 
<dt><b>-D</b>, <b>--dump</b></dt> 
<dd>compile script, dump disassembled sieve code to terminal and exit</dd> 
<dt><b>-d</b>, <b>--debug</b>[=<i>FLAGS</i>]</dt> 
<dd>debug flags (defaults to &quot;TPt&quot;)</dd> 
<dt><b>-E</b>, <b>--[no-]expression</b></dt> 
<dd>treat SCRIPT as Sieve program text</dd> 
<dt><b>-e</b>, <b>--email</b>=<i>ADDRESS</i></dt> 
<dd>override user email address</dd> 
<dt><b>--environment</b>=<i>NAME=VALUE</i></dt> 
<dd>set sieve environment value</dd> 
<dt><b>-f</b>, <b>--mbox-url</b>=<i>MBOX</i></dt> 
<dd>mailbox to sieve (defaults to user's mail spool)</dd> 
<dt><b>-k</b>, <b>--[no-]keep-going</b></dt> 
<dd>keep on going if execution fails on a message</dd> 
<dt><b>--line-info</b>=<i>BOOL</i></dt> 
<dd>print source location along with action logs (default)</dd> 
<dt><b>-n</b>, <b>--[no-]dry-run</b>, <b>--no-actions</b></dt> 
<dd>do not execute any actions, just print what would be done</dd> 
<dt><b>--no-program-name</b></dt> 
<dd>do not prefix diagnostic messages with the program name</dd> 
<dt><b>-t</b>, <b>--ticket</b>=<i>TICKET</i></dt> 
<dd>ticket file for user authentication</dd> 
<dt><b>-v</b>, <b>--[no-]verbose</b></dt> 
<dd>log all actions</dd> 
<dt><b>--variable</b>=<i>NAME=VALUE</i></dt> 
<dd>set sieve variable</dd>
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
<dd>Sieve options</dd></dl>
<dl> 
<dt><b>--clear-include-path</b></dt> 
<dd>clear Sieve include path</dd> 
<dt><b>--clear-library-path</b>, <b>--clearpath</b></dt> 
<dd>clear Sieve library path</dd> 
<dt><b>-I</b>, <b>--includedir</b>=<i>DIR</i></dt> 
<dd>append DIR to the list of directories searched for include files</dd> 
<dt><b>-L</b>, <b>--libdir</b>=<i>DIR</i></dt> 
<dd>append DIR to the list of directories searched for library files</dd> 
<dt><b>--libdir-prefix</b>=<i>DIR</i></dt> 
<dd>add DIR to the beginning of the list of directories searched for library files</dd>
<dd>Configuration handling</dd></dl>
<dl> 
<dt><b>--config-file</b>=<i>FILE</i></dt> 
<dd>load this configuration file; implies <b>--no-config</b></dd> 
<dt><b>--config-lint</b></dt> 
<dd>check configuration file syntax and exit</dd> 
<dt><b>--config-verbose</b></dt> 
<dd>verbosely log parsing of the configuration files</dd> 
<dt><b>--no-config</b></dt> 
<dd>do not load site and user configuration files</dd> 
<dt><b>--no-site-config</b></dt> 
<dd>do not load site-wide configuration file</dd> 
<dt><b>--no-user-config</b></dt> 
<dd>do not load user configuration file</dd> 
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
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>Sieve-specific debug levels:</p>
<p>trace1 - print parse tree before optimization trace2 - print parse tree after optimization trace3 - print parser traces trace4 - print tests and actions being executed trace9 - print each Sieve instruction being executed</p>
<p>Compatibility debug flags: g - main parser traces T - mailutils traces (same as <b>--debug-level</b>=<i>sieve</i>.trace0-trace1) P - network protocols (same as <b>--debug-level</b>=<i>sieve</i>.=prot) t - sieve trace (same as <b>--debug-level</b>=<i>sieve</i>.=trace4) i - sieve instructions trace (same as <b>--debug-level</b>=<i>sieve</i>.=trace9)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-mailutils@gnu.org&gt;. <br/> GNU Mailutils home page: &lt;http://mailutils.org&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2025 Free Software Foundation, inc. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The complete GNU mailutils documentation is maintained as a Texinfo manual. If the <b>mailutils-doc</b> package is installed, the command</p>
<dl> 
 
<dd><b>info mailutils</b></dd>
</dl>
<p>should give you access to the complete manual. <br/> You can also find this manual online in the GNU mailutils webpage: <br/> https://www.gnu.org/software/mailutils/manual/index.html. <br/> Please note this manpage was automatically generated by the Debian mailutils packagers. Do not file bugs for its content to the GNU Mailutils upstream authors.</p>
