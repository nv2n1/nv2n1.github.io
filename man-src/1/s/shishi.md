---
title: "shishi(1)"
name: "shishi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shishi/"
description: "shishi – Shishi client tool"
---

<p>shishi – Shishi client tool</p> <h2>SYNOPSIS</h2>
<pre><code>shishi [OPTION]... [CLIENT [SERVER]]...</code></pre><h2>DESCRIPTION</h2>
<p>Shishi command line client. If no command is given, Shishi acquire or list a valid ticket for you, identified by CLIENT (if empty, default username in default realm), for the service SERVER (if empty, ticket granting ticket for client realm).</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-d</b>, <b>--destroy</b></dt> 
<dd>Destroy tickets in local cache, limited by any <b>--client-name</b> or <b>--server-name</b>. (default=off)</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List tickets in local cache, limited by any <b>--client-name</b> and <b>--server-name</b>. (default=off)</dd> 
<dt><b>-r</b>, <b>--renew</b></dt> 
<dd>Renew ticket. Use <b>--server-name</b> to specify ticket, default is the most recent renewable ticket granting ticket for the default realm. (default=off)</dd>
</dl> <h3>Flags:</h3>
<dl> 
<dt><b>--forwardable</b></dt> 
<dd>Get a forwardable ticket, i.e., one that can be used to get forwarded tickets. (default=off)</dd> 
<dt><b>--forwarded</b></dt> 
<dd>Get a forwarded ticket. (default=off)</dd> 
<dt><b>--proxiable</b></dt> 
<dd>Get a proxiable ticket, i.e., one that can be used to get proxy tickets. (default=off)</dd> 
<dt><b>--proxy</b></dt> 
<dd>Get a proxy ticket. (default=off)</dd> 
<dt><b>--renewable</b></dt> 
<dd>Get a renewable ticket. (default=off)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--client-name</b>=<i>NAME</i></dt> 
<dd>Client name. Default is login username.</dd> 
<dt><b>-E</b>, <b>--encryption-type</b>=<i>ETYPE</i>,[ETYPE...]</dt> 
<dd>Encryption types to use. ETYPE is either</dd> 
<dt>registered name or integer.</dt> 
<dd>Valid values</dd> 
<dt>include 'aes128', 'aes256', 'aes' (same as</dt> 
<dd>'aes256'), '3des', 'des-md5', 'des-md4', 'des-crc', 'des' (same as 'des-md5'), and 'arcfour'.</dd> 
<dt><b>-e</b>, <b>--endtime</b>=<i>STRING</i></dt> 
<dd>Specify when ticket validity should expire. The time syntax may be relative (to the start time), such as '20 hours', or absolute, such as '2001-02-03 04:05:06 CET'. The default is 8 hours after the start time.</dd> 
<dt><b>--realm</b>=<i>STRING</i></dt> 
<dd>Set default realm.</dd> 
<dt><b>--renew-till</b>=<i>STRING</i></dt> 
<dd>Specify renewable life of ticket. Implies <b>--renewable</b>. Accepts same time syntax as <b>--endtime</b>. If <b>--renewable</b> is specified, the default is 1 week after the start time.</dd> 
<dt><b>--server-name</b>=<i>NAME</i></dt> 
<dd>Server name. Default is 'krbtgt/REALM' where REALM is client realm.</dd> 
<dt><b>-s</b>, <b>--starttime</b>=<i>STRING</i></dt> 
<dd>Specify when ticket should start to be valid. Accepts same time syntax as <b>--endtime</b>. The default is to become valid immediately.</dd> 
<dt><b>--ticket-granter</b>=<i>NAME</i></dt> 
<dd>Service name in ticket to use for authenticating request. Only for TGS. Defaults to 'krbtgt/REALM@REALM' where REALM is client realm.</dd>
</dl> <h3>Other options:</h3>
<p><b>--configuration-file</b>=<i>FILE</i> Read user configuration from FILE.</p>
<dl> 
<dt><b>-c</b>, <b>--ticket-file</b>=<i>FILE</i></dt> 
<dd>Read tickets from FILE.</dd> 
<dt><b>-o</b>, <b>--library-options</b>=<i>STRING</i></dt> 
<dd>Parse STRING as a configuration file statement.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't produce any diagnostic output. (default=off)</dd> 
<dt><b>--system-configuration-file</b>=<i>FILE</i></dt> 
<dd>Read system configuration from FILE.</dd> 
<dt><b>--ticket-write-file</b>=<i>FILE</i></dt> 
<dd>Write tickets from FILE. Default is to write them back to where they were read from.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce verbose output. Use multiple times to increase amount of information.</dd>
</dl>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-shishi@gnu.org <br/> GNU Shishi home page: &lt;https://www.gnu.org/software/shishi/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Simon Josefsson. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
