---
title: "mumble-server(1)"
name: "mumble-server"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mumble-server/"
description: "mumble-server – VoIP server."
---

<p>mumble-server – VoIP server.</p> <h2>SYNOPSIS</h2>
<pre><code>mumble-server [-ini inifile] [-fg] [-v]
mumble-server -supw password [serverid]
mumble-server -readsupw [serverid]
mumble-server -disablesu [serverid]
mumble-server -limits
mumble-server -wipessl
mumble-server -wipelogs
mumble-server -loggroups
mumble-server -logacls
mumble-server -license
mumble-server -authors
mumble-server -third-party-licenses
mumble-server -version|--version
mumble-server -h|-help|--help</code></pre><h2>DESCRIPTION</h2>
<p>mumble-server is the server component of Mumble, a low-latency, high quality VoIP application.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, -help, --help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>-ini <i>inifile</i></b></dt> 
<dd>Specify which ini file to use. Without this option, mumble-server will search for a murmur.ini file and will fall back to builtin defaults if one isn't found.</dd> 
<dt><b>-fg</b></dt> 
<dd>Run in the foreground (do not fork).</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode, slightly more information is logged.</dd> 
<dt><b>-supw <i>password</i> [<i>serverid</i>]</b></dt> 
<dd>This sets the SuperUser password for a server. SuperUser is a special account (similar to root) which bypasses all access controls. This command may be used while the server is running. Optionally takes a <i>serverid</i> representing the virtual server to set the password for.</dd> 
<dt><b>-readsupw [<i>serverid</i>]</b></dt> 
<dd>Reads SuperUser password from stdin. Optionally takes a <i>serverid</i> representing the virtual server to set the password for.</dd> 
<dt><b>-disablesu [<i>serverid</i>]</b></dt> 
<dd>Disables the SuperUser account. Optionally takes a <i>serverid</i> representing the virtual server to disable the SuperUser account on. <p>Disabling the SuperUser account makes it impossible to log in as SuperUser until a new password is set. You can set a new SuperUser password with the -supw parameter.</p> </dd> 
<dt><b>-limits</b></dt> 
<dd>Tests and shows how many file descriptors and threads can be created. The purpose of this option is to test how many clients the server can handle. The server will exit after this test.</dd> 
<dt><b>-wipessl</b></dt> 
<dd>Remove SSL certificates from database.</dd> 
<dt><b>-wipelogs</b></dt> 
<dd>Remove all log entries from database.</dd> 
<dt><b>-loggroups</b></dt> 
<dd>Turns on logging for group changes for all servers.</dd> 
<dt><b>-logacls</b></dt> 
<dd>Turns on logging for ACL changes for all servers.</dd> 
<dt><b>-license</b></dt> 
<dd>Show mumble-server's license.</dd> 
<dt><b>-authors</b></dt> 
<dd>Show mumble-server's authors.</dd> 
<dt><b>-third-party-licenses</b></dt> 
<dd>Show licenses for third-party software used by mumble-server.</dd> 
<dt><b>-version, --version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Perform a log rotation. This causes mumble-server to re-open its log file.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Gracefully reload the TLS settings specified in murmur.ini without interrupting service. <p>When this signal is received, the server will apply the new TLS settings (certificate, private key, and Diffie-Hellman parameters) to all virtual servers that use the TLS settings from murmur.ini.</p> <p>Virtual servers that have overridden the settings from murmur.ini will not be affected by this signal. Those servers can be updated using the updateCertificate RPC call.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mumble/">mumble</a></b>(1), <b>murmur-user-wrapper</b>(1).</p> <h2>AUTHORS</h2>
<p>mumble and mumble-server were written by The Mumble Developers.</p>
