---
title: "gtlsshd(8)"
name: "gtlsshd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gtlsshd/"
description: "gtlsshd – Server for shell over TLS"
---

<p>gtlsshd – Server for shell over TLS</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtlsshd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gtlsshd</b> program receives connections from gtlssh, authenticates the connections, and connects them to a shell or a program as requested.</p>
<p><b>gtlsshd</b> will listen on both SCTP and TCP sockets unless told otherwise.</p>
<p><b>gtlsshd</b> uses openssl public key certificate authentication both directions. When something connections, it uses standard SSL handling to validate itself to the user with the given key and certificate files.</p>
<p>On SSL does its job, it then runs an authentication protocol for the user on top of the SSL connection. The user sends the username, and gtlsshd will use the $HOME/.gtlssh/allowed_certs directory to authenticate a certificate the user presents. If the user doesn't have a certificate that matches the presented certificate, <b>gtlsshd</b> will attempt a normal password login if that is enabled.</p> <h2>WINDOWS HACKS</h2>
<p>See &quot;WINDOWS HACKS&quot; in the gtlssh-keygen.1 man page for information about special windows configuration.</p> <h2>TWO-FACTOR AUTHENTICATION</h2>
<p><b>gtlsshd</b> supports two-factor authentication in a number of ways. The certauth gensio supports sending a second authentication token, gtlsshd will pick that up and use it if PAM asks for it. If it's not there but PAM asks for it, it will interactively prompt the user for the token unless <i>--nointeractive</i> is specified.</p>
<p>This requires, of course, proper PAM setup. It also direclty supports second authentication tokens with certificates. You can specify a different PAM authentication script for logins done with certificates using <i>--pam-cert-auth</i> to allow a second factor to be added for just certificate authentications.</p>
<p>You can request that the other end prompt for a second-factor authentication token and send it along with the password by adding the <i>--do-2fa</i> option. This will cause the other end to always ask for a second factor.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-p|--port port</i></dt> 
<dd>Use the given port instead of the default port.</dd> 
<dt><i>-h|--keyfile file</i></dt> 
<dd>Use the given file for the key instead of the default. Defaults to sysconfidr/gtlssh/gtlsshd.key. On unix sysconfdir is generally /etc. On Windows it is one directory up from the executable with /etc appended.</dd> 
<dt><i>-c|--certfile file</i></dt> 
<dd>Set the certificate to use. Defaults to sysconfdir/gtlssh/gtlsshd.crt. On unix sysconfdir is generally /etc. On Windows it is one directory up from the executable with /etc appended.</dd> 
<dt><i>--permit-root</i></dt> 
<dd>Allow root logins. Otherwise root or uid=0 is denied.</dd> 
<dt><i>--allow-password</i></dt> 
<dd>Allow password logins. By default only certificate-based logins are allowed. Passwords are much less secure than certificate logins, so their use is discouraged.</dd> 
<dt><i>--require-password</i></dt> 
<dd>Require a password in addition to certificate logins. This is primarily for Windows systems that really need a password to be able to log in properly. <p>On Unix system, you generally use PAM for this, but if you set up PAM to require passwords even with certificates, you should also set this option so the password is transferred as part of the authentication protocol and not interactively.</p> </dd> 
<dt><i>--do-2fa</i></dt> 
<dd>Enable 2-factor authentication. This means that 2-factor authentication is enabled in PAM for gtlssh. This will cause the client end to request 2-factor data and transmit it over along with the password. During authentication, it is expected that PAM will request two authentication tokens and the first will be the password (if certificate failed). Note that this is not required to do 2-factor auth, but is useful to allow gtlssh to read the 2-factor data and transfer it as part of the login data.</dd> 
<dt><i>--pam-cert-auth &lt;name&gt;</i></dt> 
<dd>If the connection is authorized with a certificate, still do a PAM authentication, but use the given name as the program name for PAM to use to find the rules. This will allow 2-factor auth to be done on a certificate login, as the given set of rules can be written to only do the second factor authentication part.</dd> 
<dt><i>--pam-service &lt;name&gt;</i></dt> 
<dd>Use the given name for the pam service, instead of using the program's name.</dd> 
<dt><i>--use-login, --no-use-login</i></dt> 
<dd>Use or do not use the login program to log the user in. Some systems work better with login, others work fine to directly execute the shell. The default depends on the system and should be best.</dd> 
<dt><i>--oneshot</i></dt> 
<dd>Do not fork the program at the beginning or when a connection is received. This allows easier debugging of the program.</dd> 
<dt><i>--nodaemon</i></dt> 
<dd>Do not daemonize (double fork) the program.</dd> 
<dt><i>--nointeractive</i></dt> 
<dd>Disable interactive logins. All authentication information must be passed in via the protocol. This is different than gtlssh's view of interactive, which affects how I/O is done. This only affects prompting for credentials interactively.</dd> 
<dt><i>--sctp</i></dt> 
<dd>Enable SCTP support.</dd> 
<dt><i>--notcp</i></dt> 
<dd>Disable TCP support</dd> 
<dt><i>--other_acc &lt;accepter&gt;</i></dt> 
<dd>Enable the given accepter to receive connections for gtlsshd. This does not disable TCP or SCTP.</dd> 
<dt><i>-P|--pidfile file</i></dt> 
<dd>Create a standard pidfile using the given filename.</dd> 
<dt><i>-4</i></dt> 
<dd>Do IPv4 only.</dd> 
<dt><i>-6</i></dt> 
<dd>Do IPv6 only.</dd> 
<dt><i>-m, --enable-mdns</i></dt> 
<dd>Enable MDNS service for this device. This allows gtlssh to find this with &quot;gtlssh -m &lt;name&gt;&quot;.</dd> 
<dt><i>--mdns-name &lt;name&gt;</i></dt> 
<dd>Sets the name used for finding this connection with mdns. The default is the first part of the hostname, before the first '.', if any.</dd> 
<dt><i>--startup-retries</i></dt> 
<dd>The number of times gtlsshd will retry creating the accepter. It retries once a second. Generally, if creating the accepter fails, that means the nameserver is not yet operational and converting the local name to an address fails, so this can help with the resolver not being ready when gtlsshd starts. Default is 30.</dd> 
<dt><i>-d|--debug</i></dt> 
<dd>Generate debugging output. Specifying more than once increases the output. This also causes syslog output to go to standard error.</dd> 
<dt><i>--version</i></dt> 
<dd>Print the version number and exit.</dd> 
<dt><i>-h|--help</i></dt> 
<dd>Help output  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gensio(5), gtlssh(1), gtlssh-keygen(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
