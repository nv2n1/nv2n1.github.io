---
title: "sudo_sendlog(8)"
name: "sudo_sendlog"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sudo_sendlog/"
description: "sudo_sendlog – send sudo I/O log to log server"
---

<p><code>sudo_sendlog</code> – send sudo I/O log to log server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sudo_sendlog</code></td> <td>[<code>-AnV</code>] [<code>-b</code> <var>ca_bundle</var>] [<code>-c</code> <var>cert_file</var>] [<code>-h</code> <var>host</var>] [<code>-i</code> <var>iolog-id</var>] [<code>-k</code> <var>key_file</var>] [<code>-p</code> <var>port</var>] [<code>-r</code> <var>restart-point</var>] [<code>-R</code> <var>reject-reason</var>] [<code>-s</code> <var>stop-point</var>] [<code>-t</code> <var>number</var>] <var>path</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sudo_sendlog</code> can be used to send the existing <code>sudoers</code> I/O log <var>path</var> to a remote log server such as <a href="/docs/linux/man/8-sudo_logsrvd/">sudo_logsrvd</a>(8) for central storage.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code>, <code>--accept-only</code></dt> 
<dd>Only send the accept event, not the I/O associated with the log. This can be used to test the logging of accept events without any associated I/O.</dd> 
<dt><code>-b</code>, <code>--ca-bundle</code></dt> 
<dd>The path to a certificate authority bundle file, in PEM format, to use instead of the system's default certificate authority database when authenticating the log server. The default is to use the system's default certificate authority database.</dd> 
<dt><code>-c</code>, <code>--cert</code></dt> 
<dd>The path to the client's certificate file in PEM format. This setting is required when the connection to the remote log server is secured with TLS.</dd> 
<dt><code>--help</code></dt> 
<dd>Display a short help message to the standard output and exit.</dd> 
<dt><code>-h</code>, <code>--host</code></dt> 
<dd>Connect to the specified <var>host</var> instead of localhost.</dd> 
<dt><code>-i</code>, <code>--iolog-id</code></dt> 
<dd>Use the specified <var>iolog-id</var> when restarting a log transfer. The <var>iolog-id</var> is reported by the server when it creates the remote I/O log. This option may only be used in conjunction with the <code>-r</code> option.</dd> 
<dt><code>-k</code>, <code>--key</code></dt> 
<dd>The path to the client's private key file in PEM format. This setting is required when the connection to the remote log server is secured with TLS.</dd> 
<dt><code>-n</code>, <code>--no-verify</code></dt> 
<dd>If specified, the server's certificate will not be verified during the TLS handshake. By default, <code>sudo_sendlog</code> verifies that the server's certificate is valid and that it contains either the server's host name or its IP address. This setting is only supported when the connection to the remote log server is secured with TLS.</dd> 
<dt><code>-p</code>, <code>--port</code></dt> 
<dd>Use the specified network <var>port</var> when connecting to the log server instead of the default, port 30344.</dd> 
<dt><code>-r</code>, <code>--restart</code></dt> 
<dd>Restart an interrupted connection to the log server. The specified <var>restart-point</var> is used to tell the server the point in time at which to continue the log. The <var>restart-point</var> is specified in the form “seconds,nanoseconds” and is usually the last commit point received from the server. The <code>-i</code> option must also be specified when restarting a transfer.</dd> 
<dt><code>-R</code>, <code>--reject</code></dt> 
<dd>Send a reject event for the command using the specified <var>reject-reason</var>, even though it was actually accepted locally. This can be used to test the logging of reject events; no I/O will be sent.</dd> 
<dt><code>-s</code>, <code>--stop-after</code></dt> 
<dd>Stop sending log records and close the connection when <var>stop-point</var> is reached. This can be used for testing purposes to send a partial I/O log to the server. Partial logs can be restarted using the <code>-r</code> option. The <var>stop-point</var> is an elapsed time specified in the form “seconds,nanoseconds”.</dd> 
<dt><code>-t</code>, <code>--test</code></dt> 
<dd>Open <var>number</var> simultaneous connections to the log server and send the specified I/O log file on each one. This option is useful for performance testing.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the <code>sudo_sendlog</code> version and exit.</dd>
</dl> <h3>Debugging sendlog</h3>
<p><code>sudo_sendlog</code> supports a flexible debugging framework that is configured via <i>Debug</i> lines in the sudo.conf(5) file.</p>
<p>For more information on configuring sudo.conf(5), refer to its manual.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/sudo.conf</dt> 
<dd>Sudo front-end configuration</dd>
</dl> <h2>SEE ALSO</h2>
<p>sudo.conf(5), sudo_logsrv.proto(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8), <a href="/docs/linux/man/8-sudo_logsrvd/">sudo_logsrvd</a>(8)</p> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>sudo_sendlog</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>sudo_sendlog</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>
