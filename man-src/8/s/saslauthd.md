---
title: "saslauthd(8)"
name: "saslauthd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saslauthd/"
description: "saslauthd – sasl authentication server"
---

<p><code>saslauthd</code> – sasl authentication server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>saslauthd</code></td> <td><code>-a</code> <var>authmech</var> [<code>-Tvdchlr</code>] [<code>-O</code> <var>option</var>] [<code>-m</code> <var>mux_path</var>] [<code>-n</code> <var>threads</var>] [<code>-s</code> <var>size</var>] [<code>-t</code> <var>timeout</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>saslauthd</code> is a daemon process that handles plaintext authentication requests on behalf of the SASL library.</p>
<p>The server fulfills two roles: it isolates all code requiring superuser privileges into a single process, and it can be used to provide <i>proxy</i> authentication services to clients that do not understand SASL based authentication.</p>
<p><code>saslauthd</code> should be started from the system boot scripts when going to multi-user mode. When running against a protected authentication database (e.g. the <code>shadow</code> mechanism), it must be run as the superuser. Otherwise it is recommended to run daemon unprivileged as saslauth:saslauth, requiring the runtime directory to have root:saslauthd owner. You can do so by following these steps in machines using <a href="/docs/linux/man/1-systemd/">systemd</a>(1) :</p>

<ol> <li>create directory /etc/systemd/system/saslauthd.service.d/</li> <li>create file /etc/systemd/system/saslauthd.service.d/user.conf with content <pre>[Service]
User=saslauth
Group=saslauth

    </pre> </li> <li>Reload systemd service file: run “systemctl daemon-reload”</li>
</ol> <h3>Options</h3>
<p>Options named by lower-case letters configure the server itself. Upper-case options control the behavior of specific authentication mechanisms; their applicability to a particular authentication mechanism is described in the AUTHENTICATION MECHANISMS section.</p>
<dl> 
<dt><code>-a</code> <var>authmech</var></dt> 
<dd>Use <var>authmech</var> as the authentication mechanism. (See the AUTHENTICATION MECHANISMS section below.) This parameter is mandatory.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>A mechanism specific option (e.g. rimap hostname or config file path)</dd> 
<dt><code>-H</code> <var>hostname</var></dt> 
<dd>The remote host to be contacted by the <code>rimap</code> authentication mechanism. (Deprecated, use -O instead)</dd> 
<dt><code>-m</code> <var>path</var></dt> 
<dd>Use <var>path</var> as the pathname to the named socket to listen on for connection requests. This must be an absolute pathname, and MUST NOT include the trailing &quot;/mux&quot;. Note that the default for this value is &quot;/var/state/saslauthd&quot; (or what was specified at compile time) and that this directory must exist for saslauthd to function.</dd> 
<dt><code>-n</code> <var>threads</var></dt> 
<dd>Use <var>threads</var> processes for responding to authentication queries. (default: 5) A value of zero will indicate that saslauthd should fork an individual process for each connection. This can solve leaks that occur in some deployments.</dd> 
<dt><code>-s</code> <var>size</var></dt> 
<dd>Use <var>size</var> as the table size of the hash table (in kilobytes)</dd> 
<dt><code>-t</code> <var>timeout</var></dt> 
<dd>Use <var>timeout</var> as the expiration time of the authentication cache (in seconds)</dd> 
<dt><code>-T</code></dt> 
<dd>Honour time-of-day login restrictions.</dd> 
<dt><code>-h</code></dt> 
<dd>Show usage information</dd> 
<dt><code>-c</code></dt> 
<dd>Enable caching of authentication credentials</dd> 
<dt><code>-l</code></dt> 
<dd>Disable the use of a lock file for controlling access to accept().</dd> 
<dt><code>-r</code></dt> 
<dd>Combine the realm with the login (with an '@' sign in between). e.g. login: &quot;foo&quot; realm: &quot;bar&quot; will get passed as login: &quot;foo@bar&quot;. Note that the realm will still be passed, which may lead to unexpected behavior for authentication mechanisms that make use of the realm, however for mechanisms which don't, such as <var>getpwent</var>, this is the only way to authenticate domain-specific users sharing the same userid.</dd> 
<dt><code>-v</code></dt> 
<dd>Print the version number and available authentication mechanisms on standard error, then exit.</dd> 
<dt><code>-d</code></dt> 
<dd>Debugging mode.</dd>
</dl> <h3>Logging</h3>
<p><code>saslauthd</code> logs its activities via <code>syslogd</code> using the <code>LOG_AUTH</code> facility.</p> <h2>AUTHENTICATION MECHANISMS</h2>
<p><code>saslauthd</code> supports one or more &quot;authentication mechanisms&quot;, dependent upon the facilities provided by the underlying operating system. The mechanism is selected by the <code>-a</code> flag from the following list of choices:</p>
<dl> 
<dt><code>dce</code></dt> 
<dd><i>(AIX)</i> <p>Authenticate using the DCE authentication environment.</p> </dd> 
<dt><code>getpwent</code></dt> 
<dd><i>(All platforms)</i> <p>Authenticate using the <code>getpwent</code>() library function. Typically this authenticates against the local password file. See your system's <a href="/docs/linux/man/3-getpwent/">getpwent</a>(3) man page for details.</p> </dd> 
<dt><code>kerberos4</code></dt> 
<dd><i>(All platforms)</i> <p>Authenticate against the local Kerberos 4 realm. (See the NOTES section for caveats about this driver.)</p> </dd> 
<dt><code>kerberos5</code></dt> 
<dd><i>(All platforms)</i> <p>Authenticate against the local Kerberos 5 realm.</p> </dd> 
<dt><code>pam</code></dt> 
<dd><i>(Linux, Solaris)</i> <p>Authenticate using Pluggable Authentication Modules (PAM).</p> </dd> 
<dt><code>rimap</code></dt> 
<dd><i>(All platforms)</i> <p>Forward authentication requests to a remote IMAP server. This driver connects to a remote IMAP server, specified using the -O flag, and attempts to login (via an IMAP ‘<code>LOGIN</code>’ command) using the credentials supplied to the local server. If the remote authentication succeeds the local connection is also considered to be authenticated. The remote connection is closed as soon as the tagged response from the ‘<code>LOGIN</code>’ command is received from the remote server.</p> <p>The <var>option</var> parameter to the <code>-O</code> flag describes the remote server to forward authentication requests to. <var>hostname</var> can be a hostname (imap.example.com) or a dotted-quad IP address (192.168.0.1). The latter is useful if the remote server is multi-homed and has network interfaces that are unreachable from the local IMAP server. The remote host is contacted on the ‘<code>imap</code>’ service port. A non-default port can be specified by appending a slash and the port name or number to the <var>hostname</var> argument.</p> <p>The <code>-O</code> flag and argument are mandatory when using the <code>rimap</code> mechanism.</p> </dd> 
<dt><code>shadow</code></dt> 
<dd><i>(AIX, Irix, Linux, Solaris)</i> <p>Authenticate against the local &quot;shadow password file&quot;. The exact mechanism is system dependent. <code>saslauthd</code> currently understands the <code>getspnam</code>() and <code>getuserpw</code>() library routines. Some systems honour the <code>-T</code> flag.</p> </dd> 
<dt><code>sasldb</code></dt> 
<dd><i>(All platforms)</i> <p>Authenticate against the SASL authentication database. Note that this is probably not what you want to use, and is even disabled at compile-time by default. If you want to use sasldb with the SASL library, you probably want to use the pwcheck_method of &quot;auxprop&quot; along with the sasldb auxprop plugin instead.</p> </dd> 
<dt><code>ldap</code></dt> 
<dd><i>(All platforms that support OpenLDAP 2.0 or higher)</i> <p>Authenticate against an ldap server. The ldap configuration parameters are read from /etc/saslauthd.conf. The location of this file can be changed with the -O parameter. See the LDAP_SASLAUTHD file included in the cyrus-sasl2-doc package for the list of available parameters.</p> </dd> 
<dt><code>sia</code></dt> 
<dd><i>(Digital UNIX)</i> <p>Authenticate using the Digital UNIX Security Integration Architecture (a.k.a. &quot;enhanced security&quot;).</p> </dd>
</dl> <h2>NOTES</h2>
<p>The <code>kerberos4</code> authentication driver consumes considerable resources. To perform an authentication it must obtain a ticket granting ticket from the TGT server <b>on every authentication request.</b> The Kerberos library routines that obtain the TGT also create a local ticket file, on the reasonable assumption that you will want to save the TGT for use by other Kerberos applications. These ticket files are unusable by <code>saslauthd</code> , however there is no way not to create them. The overhead of creating and removing these ticket files can cause serious performance degradation on busy servers. (Kerberos was never intended to be used in this manner, anyway.)</p> <h2>FILES</h2>
<dl> 
<dt>/var/run/saslauthd/mux</dt> 
<dd>The default communications socket.</dd> 
<dt>/etc/saslauthd.conf</dt> 
<dd>The default configuration file for ldap support.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-passwd/">passwd</a>(1), <a href="/docs/linux/man/3-getpwent/">getpwent</a>(3), <a href="/docs/linux/man/3-getspnam/">getspnam</a>(3), getuserpw(3), <a href="/docs/linux/man/3-sasl_checkpass/">sasl_checkpass</a>(3) sia_authenticate_user(3),</p>
