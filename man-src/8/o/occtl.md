---
title: "occtl(8)"
name: "occtl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-occtl/"
description: "occtl – OpenConnect VPN server control tool"
---

<p><b>occtl</b> - OpenConnect VPN server control tool</p> <h2>SYNOPSIS</h2>
<pre><code>occtl [OPTIONS...] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>This a control tool that can be used to send commands to ocserv. When called without any arguments the tool can be used interactively, where each command is entered on a command prompt; alternatively the tool can be called with the command specified as parameter. In the latter case the tool's exit code will reflect the successful execution of the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --socket-file</b>=<i>FILE</i></dt> 
<dd>Specify the server's occtl socket file. This option is only needed if you have multiple servers.</dd> 
<dt><b>-j, --json</b></dt> 
<dd>Output will be JSON formatted. This option can only be used with non-interactive output, e.g., 'occtl --json show users'.</dd> 
<dt><b>-n, --no-pager</b></dt> 
<dd>No pager will be used over output data.</dd> 
<dt><b>--debug</b></dt> 
<dd>Provide more verbose information in some commands.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version of program and exit.</dd>
</dl> <h2>COMMANDS</h2>
<p>Commands can be passed as arguments on the command line or entered interactively at the prompt when occtl is run without a command argument.</p> <h3>Informational commands</h3>
<dl> 
<dt><b>show status</b></dt> 
<dd>Display server-wide statistics: uptime, number of active sessions, number of banned IPs, and other aggregate counters.</dd> 
<dt><b>show users</b></dt> 
<dd>List all currently connected users together with their session ID, assigned VPN IP address, and connection duration.</dd> 
<dt><b>show user</b> <i>NAME</i></dt> 
<dd>Display detailed information about a specific connected user, including their assigned addresses, group, and traffic statistics.</dd> 
<dt><b>show id</b> <i>ID</i></dt> 
<dd>Display detailed information about the connection identified by its numeric session ID.</dd> 
<dt><b>show iroutes</b></dt> 
<dd>List the internal routes that connected clients have advertised to the server via the <b>iroute</b> per-user/group configuration option. These routes are optionally redistributed to other clients when <b>expose-iroutes</b> is enabled.</dd> 
<dt><b>show events</b></dt> 
<dd>Display a live log of connection and disconnection events.</dd>
</dl> <h3>Session management</h3>
<dl> 
<dt><b>disconnect user</b> <i>NAME</i></dt> 
<dd>Terminate the active VPN connection of the named user. The user's session cookie remains valid; the user can reconnect immediately using the same cookie (subject to cookie-timeout).</dd> 
<dt><b>disconnect id</b> <i>ID</i></dt> 
<dd>Terminate the VPN connection identified by its numeric session ID. The session ID is shown by <b>show users</b> and <b>show id</b>. The cookie associated with that session remains valid.</dd> 
<dt><b>terminate user</b> <i>NAME</i></dt> 
<dd>Disconnect the named user and permanently invalidate all of their session cookies. The user must re-authenticate from scratch on the next connection attempt.</dd> 
<dt><b>terminate id</b> <i>ID</i></dt> 
<dd>Disconnect the connection identified by its numeric session ID and invalidate the associated cookie.</dd> 
<dt><b>terminate session</b> <i>SID</i></dt> 
<dd>Invalidate a session by its session ID (SID) without requiring an active connection. Use this to revoke a cookie held by a client that has already disconnected but whose session is still listed by <b>show sessions valid</b>.</dd> 
<dt><b>show sessions all</b></dt> 
<dd>List every known session, including sessions that are still in the authenticating state or have been disconnected but whose cookie has not yet expired.</dd> 
<dt><b>show sessions valid</b></dt> 
<dd>List only the sessions whose cookie is still valid for reconnection. A session appears here after authentication completes and disappears when the cookie expires or is invalidated by a <b>terminate</b> command.</dd> 
<dt><b>show session</b> <i>SID</i></dt> 
<dd>Display detailed information about the session identified by its session ID (SID) string, as shown in <b>show sessions all</b> or <b>show sessions valid</b>.</dd>
</dl> <h3>IP ban management</h3>
<dl> 
<dt><b>unban ip</b> <i>IP</i></dt> 
<dd>Remove the specified IP address from the ban list immediately, regardless of the remaining ban-time. The address's accumulated ban points are also cleared. See the <b>max-ban-score</b>, <b>ban-time</b>, and <b>ban-reset-time</b> directives in ocserv.conf(8).</dd> 
<dt><b>show ip bans</b></dt> 
<dd>List all IP addresses that are currently banned. An IP is banned when its accumulated score exceeds <b>max-ban-score</b> in ocserv.conf(8).</dd> 
<dt><b>show ip ban points</b></dt> 
<dd>List all IP addresses that have accumulated ban points, including those below the ban threshold. Useful for monitoring addresses that are approaching the ban limit.</dd>
</dl> <h3>Server control</h3>
<dl> 
<dt><b>reload</b></dt> 
<dd>Signal the server to re-read its configuration file. Equivalent to sending SIGHUP to the main ocserv process. Options marked as non-reloadable in ocserv.conf(8) are not affected.</dd> 
<dt><b>stop now</b></dt> 
<dd>Gracefully shut down the server. Active VPN sessions are terminated before the process exits.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>IMPLEMENTATION NOTES</h2>
<p>This tool uses unix domain sockets to connect to ocserv.</p> <h2>EXAMPLES</h2>
<p>The tool can be run interactively when run with no arguments. When arguments are given they are interpreted as commands. For example:</p>
<dl> 
 
<dd> <pre>$ occtl show users</pre> </dd> 
 

</dl>
<p>Any command line arguments to be used as options must precede the command (if any), as shown below.</p>
<dl> 
 
<dd> <pre>$ occtl --json show users</pre> </dd> 
 

</dl> <h2>AUTHORS</h2>
<p>Written by Nikos Mavrogiannopoulos. Many people have contributed to it.</p> <h2>REPORTING BUGS</h2>
<p>Issue tracker: https://gitlab.com/openconnect/ocserv/-/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2024 Nikos Mavrogiannopoulos and others, all rights reserved. This program is released under the terms of the GNU General Public License, version 2.</p> <h2>SEE ALSO</h2>
<p>ocserv(8), ocpasswd(8)</p>
