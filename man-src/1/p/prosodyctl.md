---

title: "prosodyctl(1)"
name: "prosodyctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prosodyctl/"
description: "prosodyctl – Manage a Prosody XMPP server"
---

<p>prosodyctl – Manage a Prosody XMPP server</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>prosodyctl command [--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>prosodyctl is the control tool for the Prosody XMPP server. It may be used to control the server daemon and manage users.</p>
<p>prosodyctl needs to be executed with sufficient privileges to perform its commands. This typically means executing prosodyctl as the root user. If a user named “prosody” is found then prosodyctl will change to that user before executing its commands.</p> <h2>COMMANDS</h2> <h3>User Management</h3>
<p>In the following commands users are identified by a Jabber ID, jid, of the usual form: user@domain.</p>
<dl> 
<dt>adduser jid</dt> 
<dd>Adds a user with Jabber ID, jid, to the server. You will be prompted to enter the user’s password.</dd> 
<dt>passwd jid</dt> 
<dd>Changes the password of an existing user with Jabber ID, jid. You will be prompted to enter the user’s new password.</dd> 
<dt>deluser jid</dt> 
<dd>Deletes an existing user with Jabber ID, jid, from the server.</dd>
</dl> <h3>Daemon Management</h3>
<p>Although prosodyctl has commands to manage the prosody daemon it is recommended that you utilize your distributions daemon management features if you attained Prosody through a package.</p>
<p>To perform daemon control commands prosodyctl needs a pidfile value specified in /etc/prosody/prosody.cfg.lua. Failure to do so will cause prosodyctl to complain.</p>
<dl> 
<dt>start</dt> 
<dd>Starts the prosody server daemon. If run as root prosodyctl will attempt to change to a user named “prosody” before executing. This operation will block for up to five seconds to wait for the server to execute.</dd> 
<dt>stop</dt> 
<dd>Stops the prosody server daemon. This operation will block for up to five seconds to wait for the server to stop executing.</dd> 
<dt>restart</dt> 
<dd>Restarts the prosody server daemon. Equivalent to running prosodyctl stop followed by prosodyctl start.</dd> 
<dt>reload</dt> 
<dd>Signals the prosody server daemon to reload configuration and reopen log files.</dd> 
<dt>status</dt> 
<dd>Prints the current execution status of the prosody server daemon.</dd>
</dl> <h3>Certificates</h3>
<p>prosodyctl can create self-signed certificates, certificate requests and private keys for use with Prosody. Commands are of the form prosodyctl cert subcommand. Commands take a list of hosts to be included in the certificate.</p>
<dl> 
<dt>request hosts</dt> 
<dd>Create a certificate request (CSR) file for submission to a certificate authority. Multiple hosts can be given, sub-domains are automatically included.</dd> 
<dt>generate hosts</dt> 
<dd>Generate a self-signed certificate.</dd> 
<dt>key host [size]</dt> 
<dd>Generate a private key of `size' bits (defaults to 2048). Invoked automatically by `request' and `generate' if needed.</dd> 
<dt>config hosts</dt> 
<dd>Produce a config file for the list of hosts. Invoked automatically by `request' and `generate' if needed.</dd> 
<dt>import hosts paths</dt> 
<dd>Copy certificates for hosts into the certificate path and reload prosody.</dd>
</dl> <h3>Debugging</h3>
<p>prosodyctl can also show some information about the environment, dependencies and such to aid in debugging.</p>
<dl> 
<dt>about</dt> 
<dd>Shows environment, various paths used by Prosody and installed dependencies.</dd> 
<dt>check [what]</dt> 
<dd>Performs various sanity checks on the configuration, DNS setup and configured TLS certificates. what can be one of config, dns certs, disabled and connectivity to run only that check.</dd>
</dl> <h3>Ejabberd Compatibility</h3>
<p>ejabberd is another XMPP server which provides a comparable control tool, ejabberdctl, to control its server’s operations. prosodyctl implements some commands which are compatible with ejabberdctl. For details of how these commands work you should see ejabberdctl(8).</p>
<dl> 
 
<dd> <pre>register user server password
unregister user server
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--config filename</dt> 
<dd>Use the specified config file instead of the default.</dd> 
<dt>--root</dt> 
<dd>Don’t drop root privileges (e.g. when invoked with sudo).</dd> 
<dt>--help</dt> 
<dd>Display help text for the specified command.</dd> 
<dt>--verbose</dt> 
<dd>Increase log level to show debug messages.</dd> 
<dt>--quiet</dt> 
<dd>Reduce log level to only show errors.</dd> 
<dt>--silent</dt> 
<dd>Disable logging completely, leaving only command output.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/prosody/prosody.cfg.lua</dt> 
<dd>The main prosody configuration file. prosodyctl reads this to determine the process ID file of the prosody server daemon and to determine if a host has been configured.</dd>
</dl> <h2>ONLINE</h2>
<p>More information may be found online at: <a href="https://prosody.im/">https://prosody.im/</a></p> <h2>AUTHORS</h2>
<p>Dwayne Bent <a href="mailto:dbb.1@liqd.org">dbb.1@liqd.org</a>; Kim Alvefur.</p>
