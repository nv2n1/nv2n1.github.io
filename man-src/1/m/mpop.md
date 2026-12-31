---

title: "mpop(1)"
name: "mpop"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpop/"
description: "mpop – A POP3 client"
---

<p>mpop – A POP3 client</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Mail retrieval mode (default):</dt> 
<dd><b>mpop</b> [option...] [--] [account...] <br/> <b>mpop</b> --host=host [option...]</dd> 
<dt>Configuration mode:</dt> 
<dd><b>mpop</b> --configure &lt;mailaddress&gt;</dd> 
<dt>Server information mode:</dt> 
<dd><b>mpop</b> [option...] --serverinfo [account...] <br/> <b>mpop</b> --host=host [option...] --serverinfo</dd>
</dl><h2>DESCRIPTION</h2>
<p>In mail retrieval mode of operation, mpop retrieves mails from one or more POP3 mailboxes, optionally does some filtering, and delivers them through a mail delivery agent (MDA), to a maildir folder, or to an mbox file. Mails that were successfully delivered before will not be retrieved a second time, even if errors occur or mpop is terminated in the middle of a session. <br/> In server information mode, mpop prints information about one or more POP3 servers. <br/> If no account names are given on the command line, one named <i>default</i> will be used. <br/> The best way to start is probably to have a look at the EXAMPLES section.</p> <h2>EXIT STATUS</h2>
<p>The standard sendmail exit codes are used, as defined in sysexits.h.</p> <h2>OPTIONS</h2>
<p>Options override configuration file settings, for every used account.</p>
<dl> 
<dt><b>General Options</b></dt> 

</dl> <dl> 
<dt>--version</dt> 
<dd>Print version information, including information about the libraries used.</dd> 
<dt>--help</dt> 
<dd>Print help.</dd> 
<dt>-P, --pretend</dt> 
<dd>Print the configuration settings that would be used, but do not take further action. An asterisk (`*') will be printed instead of your password.</dd> 
<dt>-d, --debug</dt> 
<dd>Print lots of debugging information, including the whole conversation with the server. Be careful with this option: the (potentially dangerous) output will not be sanitized, and your password may get printed in an easily decodable format! <br/> This option implies --half-quiet, because the progress output would interfere with the debugging output.</dd>
</dl> <dl> 
<dt><b>Changing the mode of operation</b></dt> 

</dl> <dl> 
<dt>--configure=<i>mailaddress</i></dt> 
<dd>Generate a configuration for the given mail address and print it. This can be modified or copied unchanged to the configuration file. Note that this only works for mail domains that publish appropriate SRV records; see RFC 8314.</dd> 
<dt>-S, --serverinfo</dt> 
<dd>Print information about the POP3 server(s) and exit. This includes information about supported features (pipelining, authentication methods, TOP command, ...), about parameters (time for which mails will not be deleted, minimum time between logins, ...), and about the TLS certificate (if TLS is active).</dd>
</dl> <dl> 
<dt><b>Configuration options</b></dt> 

</dl> <dl> 
<dt>-C, --file=<i>conffile</i></dt> 
<dd>Use the given file instead of ~/.mpoprc or $XDG_CONFIG_HOME/mpop/config as the user configuration file.</dd> 
<dt>--host=<i>hostname</i></dt> 
<dd>Use this server with settings from the command line; do not use any configuration file data. This option disables loading of the configuration file. You cannot use both this option and account names on the command line.</dd> 
<dt>--port=<i>number</i></dt> 
<dd>Set the port number to connect to. See the <b>port</b> command.</dd> 
<dt>--source-ip=[<i>IP</i>]</dt> 
<dd>Set or unset an IP address to bind the socket to. See the <b>source_ip</b> command.</dd> 
<dt>--proxy-host=[<i>IP</i>|<i>hostname</i>]</dt> 
<dd>Set or unset a SOCKS proxy to use. See the <b>proxy_host</b> command.</dd> 
<dt>--proxy-port=[<i>number</i>]</dt> 
<dd>Set or unset a port number for the proxy host. See the <b>proxy_port</b> command.</dd> 
<dt>--socket=[<i>socketname</i>]</dt> 
<dd>Set or unset a local unix domain socket name to connect to. See the <b>socket</b> command.</dd> 
<dt>--timeout=(<i>off</i>|<i>seconds</i>)</dt> 
<dd>Set a network timeout. See the <b>timeout</b> command.</dd> 
<dt>--pipelining=(<i>auto</i>|<i>on</i>|<i>off)</i></dt> 
<dd>Enable or disable POP3 pipelining. See the <b>pipelining</b> command.</dd> 
<dt>--received-header[=(<i>on</i>|<i>off)]</i></dt> 
<dd>Enable or disable the Received header. See the <b>received_header</b> command.</dd> 
<dt>--auth[=(<i>on</i>|<i>method</i>)]</dt> 
<dd>Set the authentication method to automatic (with &quot;on&quot;) or manually choose an authentication method. See the <b>auth</b> command.</dd> 
<dt>--user=[<i>username</i>]</dt> 
<dd>Set or unset the user name for authentication. See the <b>user</b> command.</dd> 
<dt>--passwordeval=[<i>cmd</i>]</dt> 
<dd>Evaluate password for authentication. See the <b>passwordeval</b> command.</dd> 
<dt>--tls[=(<i>on</i>|<i>off</i>)]</dt> 
<dd>Enable or disable TLS/SSL. See the <b>tls</b> command.</dd> 
<dt>--tls-starttls[=(<i>on</i>|<i>off</i>)]</dt> 
<dd>Enable or disable STARTTLS for TLS. See the <b>tls_starttls</b> command.</dd> 
<dt>--tls-trust-file=[<i>file</i>]</dt> 
<dd>Set or unset a trust file for TLS. See the <b>tls_trust_file</b> command.</dd> 
<dt>--tls-crl-file=[<i>file</i>]</dt> 
<dd>Deprecated. Set or unset a certificate revocation list (CRL) file for TLS. See the <b>tls_crl_file</b> command.</dd> 
<dt>--tls-fingerprint=[<i>fingerprint</i>]</dt> 
<dd>Set or unset the fingerprint of a trusted TLS certificate. See the <b>tls_fingerprint</b> command.</dd> 
<dt>--tls-key-file=[<i>file</i>]</dt> 
<dd>Set or unset a key file for TLS. See the <b>tls_key_file</b> command.</dd> 
<dt>--tls-cert-file=[<i>file</i>]</dt> 
<dd>Set or unset a cert file for TLS. See the <b>tls_cert_file</b> command.</dd> 
<dt>--tls-certcheck[=(<i>on</i>|<i>off</i>)]</dt> 
<dd>Enable or disable server certificate checks for TLS. See the <b>tls_certcheck</b> command.</dd> 
<dt>--tls-priorities=[<i>priorities</i>]</dt> 
<dd>Set or unset TLS priorities. See the <b>tls_priorities</b> command.</dd> 
<dt>--tls-host-override=[<i>host</i>]</dt> 
<dd>Set or unset override for TLS host verification. See the <b>tls_host_override</b> command.</dd> 
<dt>--tls-min-dh-prime-bits=[<i>bits</i>]</dt> 
<dd>Deprecated, use --tls-priorities instead. Set or unset minimum bit size of the Diffie-Hellmann (DH) prime. See the <b>tls_min_dh_prime_bits</b> command.</dd>
</dl> <dl> 
<dt><b>Options specific to mail retrieval mode</b></dt> 

</dl> <dl> 
<dt>-q, --quiet</dt> 
<dd>Do not print status or progress information.</dd> 
<dt>-Q, --half-quiet</dt> 
<dd>Print status but not progress information.</dd> 
<dt>-a, --all-accounts</dt> 
<dd>Query all accounts in the configuration file.</dd> 
<dt>-A, --auth-only</dt> 
<dd>Authenticate only; do not retrieve mail. Useful for SMTP-after-POP.</dd> 
<dt>-s, --status-only</dt> 
<dd>Print number and size of mails in each account only; do not retrieve mail.</dd> 
<dt>-n, --only-new[=(<i>on</i>|<i>off</i>)]</dt> 
<dd>Process only new messages. See the <b>only_new</b> command.</dd> 
<dt>-k, --keep[=(<i>on</i>|<i>off</i>)]</dt> 
<dd>Do not delete mails from POP3 servers, regardless of other options or settings. See the <b>keep</b> command.</dd> 
<dt>--killsize=(<i>off</i>|<i>size</i>)</dt> 
<dd>Set or unset kill size. See the <b>killsize</b> command.</dd> 
<dt>--skipsize=(<i>off</i>|<i>size</i>)</dt> 
<dd>Set or unset skip size. See the <b>skipsize</b> command.</dd> 
<dt>--filter=[<i>program</i>]</dt> 
<dd>Set a filter which will decide whether to retrieve, skip, or delete each mail by investigating the mail's headers. See the <b>filter</b> command.</dd> 
<dt>--delivery=<i>method</i>,<i>method_arguments...</i></dt> 
<dd>How to deliver messages received from this account. See the <b>delivery</b> command. Note that a comma is used instead of a blank to separate the method from its arguments.</dd> 
<dt>--uidls-file=<i>filename</i></dt> 
<dd>File to store UIDLs in. See the <b>uidls_file</b> command.</dd>
</dl> <h2>USAGE</h2>
<p>A suggestion for a suitable configuration file can be generated using the --configure option. The default configuration file is ~/.mpoprc or $XDG_CONFIG_HOME/mpop/config. Settings in this file can be changed by command line options. <br/> A configuration file is a simple text file. Empty lines and comment lines (first non-blank character is '#') are ignored. Every other line must contain a command and may contain an argument to that command. The argument may be enclosed in double quotes (&quot;). <br/> If a file name starts with the tilde (~), this tilde will be replaced by $HOME. <br/> If a command accepts the argument <i>on</i>, it also accepts an empty argument and treats that as if it was <i>on</i>. <br/> Commands are organized in accounts. Each account starts with the <i>account</i> command and defines the settings for one POP3 account.</p>
<p>Commands are as follows:</p>
<dl> 
<dt>defaults</dt> 
<dd>Set defaults. The following configuration commands will set default values for all following account definitions.</dd> 
<dt>account <i>name</i> [:<i>account</i>[,...]]</dt> 
<dd>Start a new account definition with the given name. The current default values are filled in. <br/> If a colon and a list of previously defined accounts is given after the account name, the new account, with the filled in default values, will inherit all settings from the accounts in the list.</dd> 
<dt>eval <i>cmd</i></dt> 
<dd>Replace the current configuration file line with the first line of the output (stdout) of the command <i>cmd</i>. This can be used to decrypt settings or to create them via scripts. For example, <i>eval echo host localhost</i> replaces the current line with <i>host localhost</i>. <br/> Note that every <b>eval</b> line will be evaluated when the configuration file is read. <br/> Note that for passwords you can also use the <b>passwordeval</b> command instead of <i>eval password cmd</i>. This has the advantage that the command is only evaluated if needed.</dd> 
<dt>host <i>hostname</i></dt> 
<dd>The POP3 server to retrieve mails from. The argument may be a host name or a network address. Every account definition must contain this command.</dd> 
<dt>port <i>number</i></dt> 
<dd>The port that the POP3 server listens on. The default is 110 (&quot;pop3&quot;), unless TLS without STARTTLS is used, in which case it is 995 (&quot;pop3s&quot;).</dd> 
<dt>source_ip [<i>IP</i>]</dt> 
<dd>Set a source IP address to bind the outgoing connection to. Useful only in special cases on multi-home systems. An empty argument disables this.</dd> 
<dt>proxy_host [<i>IP|hostname</i>]</dt> 
<dd>Use a SOCKS proxy. All network traffic will go through this proxy host, including DNS queries, except for a DNS query that might be necessary to resolve the proxy host name itself (this can be avoided by using an IP address as proxy host name). An empty <i>hostname</i> argument disables proxy usage. The supported SOCKS protocol version is 5. If you want to use this with Tor, see also &quot;Using mpop with Tor&quot; below.</dd> 
<dt>proxy_port [<i>number</i>]</dt> 
<dd>Set the port number for the proxy host. An empty <i>number</i> argument resets this to the default port, which is 1080 (&quot;socks&quot;).</dd> 
<dt>socket <i>socketname</i></dt> 
<dd>Set the file name of a unix domain socket to connect to. This overrides both <b>host</b>/<b>port</b> and <b>proxy_host</b>/<b>proxy_port</b>.</dd> 
<dt>timeout (<i>off</i>|<i>seconds</i>)</dt> 
<dd>Set or unset a network timeout, in seconds. The default is 180 seconds. The argument <i>off</i> means that no timeout will be set, which means that the operating system default will be used.</dd> 
<dt>pipelining (<i>auto</i>|<i>on</i>|<i>off</i>)</dt> 
<dd>Enable or disable POP3 pipelining. You should never need to change the default setting, which is <i>auto</i>: mpop enables pipelining for POP3 servers that advertise this capability, and disables it for all other servers. Pipelining can speed up a POP3 session substantially.</dd> 
<dt>auth [(<i>on</i>|<i>method</i>)]</dt> 
<dd>Choose an authentication method. The default argument <i>on</i> chooses a method automatically. <br/> Usually a user name and a password are used for authentication. The user name is specified in the configuration file with the <b>user</b> command. There are five different methods to specify the password: <br/> 1. Add the password to the system key ring. Currently supported key rings are the Gnome key ring and the Mac OS X Keychain. For the Gnome key ring, use the command secret-tool (part of Gnome's libsecret) to store passwords: secret-tool store --label=mpop host pop.freemail.example service pop3 user joe.smith. On Mac OS X, use the following command: security add-internet-password -s pop.freemail.example -r pop3 -a joe.smith -w. In both examples, replace pop.freemail.example with the POP3 server name, and joe.smith with your user name. <br/> 2. Store the password in an encrypted files, and use <b>passwordeval</b> to specify a command to decrypt that file, e.g. using GnuPG. See EXAMPLES. <br/> 3. Store the password in the configuration file using the <b>password</b> command. (Usually it is not considered a good idea to store passwords in cleartext files. If you do it anyway, you must make sure that the file can only be read by yourself.) <br/> 4. Store the password in ~/.netrc. This method is probably obsolete. <br/> 5. Type the password into the terminal when it is required. <br/> It is recommended to use method 1 or 2. <br/> Multiple authentication methods exist. Most servers support only some of them. <br/> The following user / password methods are supported: <i>user</i> (a simple plain text method supported by all servers), <i>plain</i> (another simple cleartext method, supported by almost all servers), <i>scram-sha-1</i> and <i>scram-sha-1-plus</i> (a method that avoids cleartext passwords and requires the server to prove that it is in posession of the (hashed and salted) password, which prevents some man-in-the-middle-attacks. The <i>-plus</i> variant additionally uses TLS channel binding information for even better security guarantees), <i>scram-sha-256</i> and <i>scram-sha-256-plus</i> (same but with a stronger hash function), <i>apop</i> (an obsolete method that avoids cleartext passwords, but is not considered secure anymore), <i>cram-md5</i> (an obsolete method that avoids cleartext passwords, but is not considered secure anymore), <i>digest-md5</i> (an overcomplicated obsolete method that avoids cleartext passwords, but is not considered secure anymore), <i>login</i> (a non-standard cleartext method similar to but worse than the plain method), <i>ntlm</i> (an obscure non-standard method that is now considered broken; it sometimes requires a special domain parameter passed via <b>ntlmdomain</b>). <br/> If no method is specified, mpop will autoselect one based on security benefits. With TLS, the order is <i>scram-sha-256-plus</i>, <i>scram-sha-1-plus</i>, <i>scram-sha-256</i>, <i>scram-sha-1</i>, <i>plain</i>, followed by some of the obsolete methods if nothing else is available. Without TLS, only <i>scram-sha-256</i> and <i>scram-sha-1</i> are considered. <br/> There are currently three authentication methods that are not based on user / password information and have to be chosen manually: <i>oauthbearer</i> or its predecessor <i>xoauth2</i> (an OAuth2 token from the mail provider is used as the password. See the documentation of your mail provider for details on how to get this token. The <b>passwordeval</b> command can be used to pass the regularly changing tokens into mpop from a script or an environment variable), <i>external</i> (the authentication happens outside of the protocol, typically by sending a TLS client certificate, and the method merely confirms that this authentication succeeded), and <i>gssapi</i> (the Kerberos framework takes care of secure authentication, only a user name is required). <br/> It depends on the underlying authentication library and its version whether a particular method is supported or not. Use <b>--version</b> to find out which methods are supported.</dd> 
<dt>user <i>login</i></dt> 
<dd>Set the user name for authentication. An empty argument unsets the user name.</dd> 
<dt>password <i>secret</i></dt> 
<dd>Set the password for authentication. An empty argument unsets the password. Consider using the <b>passwordeval</b> command or a key ring instead of this command, to avoid storing cleartext passwords in the configuration file.</dd> 
<dt>passwordeval [<i>cmd</i>]</dt> 
<dd>Set the password for authentication to the output (stdout) of the command <i>cmd</i>. This can be used e.g. to decrypt password files on the fly or to query key rings, and thus to avoid storing cleartext passwords.</dd> 
<dt>ntlmdomain [<i>domain</i>]</dt> 
<dd>Set a domain for the <b>ntlm</b> authentication method. This is obsolete.</dd> 
<dt>tls [(<i>on</i>|<i>off</i>)]</dt> 
<dd>Enable or disable TLS (also known as SSL) for secured connections. <br/> Transport Layer Security (TLS) &quot;... provides communications privacy over the Internet. The protocol allows client/server applications to communicate in a way that is designed to prevent eavesdropping, tampering, or message forgery&quot; (quote from RFC2246). <br/> A server can use TLS in one of two modes: via a STARTTLS command (the session starts with the normal protocol initialization, and TLS is then started using the protocol's STARTTLS command), or immediately (TLS is initialized before the normal protocol initialization; this requires a separate port). The first mode is the default, but you can switch to the second mode by disabling <b>tls_starttls</b>. <br/> When TLS is started, the server sends a certificate to identify itself. To verify the server identity, a client program is expected to check that the certificate is formally correct and that it was issued by a Certificate Authority (CA) that the user trusts. (There can also be certificate chains with intermediate CAs.) <br/> The list of trusted CAs is specified using the <b>tls_trust_file</b> command. The default value ist &quot;system&quot; and chooses the system-wide default, but you can also choose the trusted CAs yourself. <br/> A fundamental problem with this is that you need to trust CAs. Like any other organization, a CA can be incompetent, malicious, subverted by bad people, or forced by government agencies to compromise end users without telling them. All of these things happened and continue to happen worldwide. The idea to have central organizations that have to be trusted for your communication to be secure is fundamentally broken. <br/> Instead of putting trust in a CA, you can choose to trust only a single certificate for the server you want to connect to. For that purpose, specify the certificate fingerprint with <b>tls_fingerprint</b>. This makes sure that no man-in-the-middle can fake the identity of the server by presenting you a fraudulent certificate issued by some CA that happens to be in your trust list. However, you have to update the fingerprint whenever the server certificate changes, and you have to make sure that the change is legitimate each time, e.g. when the old certificate expired. This is inconvenient, but it's the price to pay. <br/> Information about a server certificate can be obtained with <i>--serverinfo</i> <i>--tls --tls-certcheck=off</i>. This includes the issuer CA of the certificate (so you can trust that CA via <b>tls_trust_file</b>), and the fingerprint of the certificate (so you can trust that particular certificate via <b>tls_fingerprint</b>). <br/> TLS also allows the server to verify the identity of the client. For this purpose, the client has to present a certificate issued by a CA that the server trusts. To present that certificate, the client also needs the matching key file. You can set the certificate and key files using <b>tls_cert_file</b> and <b>tls_key_file</b>. This mechanism can also be used to authenticate users, so that traditional user / password authentication is not necessary anymore. See the <i>external</i> mechanism in <b>auth</b>. <br/> You can also use client certificates stored on some external authentication device by specifying GnuTLS device URIs in <b>tls_cert_file</b> and <b>tls_key_file</b>. You can find the correct URIs using <b>p11tool</b> <b>--list-privkeys --login</b> (p11tool is bundled with GnuTLS). If your device requires a PIN to access the data, you can specify that using one of the password mechanisms (e.g. <b>passwordeval</b>, <b>password</b>).</dd> 
<dt>tls_starttls [(<i>on</i>|<i>off</i>)]</dt> 
<dd>Choose the TLS variant: start TLS from within the session (<i>on</i>, default), or tunnel the session through TLS (<i>off</i>).</dd> 
<dt>tls_trust_file <i>file</i></dt> 
<dd>Activate server certificate verification using a list of trusted Certification Authorities (CAs). The default is the special value &quot;system&quot;, which selects the system default. An empty argument disables trust in CAs. If you select a file, it must be in PEM format, and you should also use <b>tls_crl_file</b>.</dd> 
<dt>tls_crl_file [<i>file</i>]</dt> 
<dd>This sets a certificate revocation list (CRL) file for TLS, to check for revoked certificates (an empty argument, which is the default, disables this). <br/> OCSP is an alternative to CRL files. When GnuTLS is used, stapled OCSP information will be checked automatically, and the MustStaple TLS extension is supported, however no manual OCSP queries will be sent when stapled OCSP information is missing. With other TLS libraries, behavior may be different.</dd> 
<dt>tls_fingerprint [<i>fingerprint</i>]</dt> 
<dd>Set the fingerprint of a single certificate to accept for TLS. This certificate will be trusted regardless of its contents (this overrides <b>tls_trust_file</b>). The fingerprint should be of type SHA256, but can for backwards compatibility also be of type SHA1 or MD5 (please avoid this). The format should be 01:23:45:67:.... Use <i>--serverinfo --tls --tls-certcheck=off --tls-fingerprint=</i> to get the server certificate fingerprint.</dd> 
<dt>tls_key_file <i>file</i></dt> 
<dd>Send a client certificate to the server (use this together with <b>tls_cert_file}</b>). The file must contain the private key of a certificate in PEM format. An empty argument disables this feature.</dd> 
<dt>tls_cert_file <i>file</i></dt> 
<dd>Send a client certificate to the server (use this together with <b>tls_key_file</b>). The file must contain a certificate in PEM format. An empty argument disables this feature.</dd> 
<dt>tls_certcheck [(<i>on</i>|<i>off</i>)]</dt> 
<dd>Enable or disable checks of the server certificate. They are enabled by default. Disabling them will override <b>tls_trust_file</b> and <b>tls_fingerprint</b>. WARNING: When the checks are disabled, TLS sessions will not be secure!</dd> 
<dt>tls_priorities [<i>priorities</i>]</dt> 
<dd>Set priorities for TLS session parameters. The default is set by the TLS library and can be selected by using an empty argument to this command. The interpretation of the <i>priorities</i> string depends on the TLS library. Use <i>--version</i> to find out which TLS library you use. <br/> For GnuTLS, see the section on Priority Strings in the manual. <br/> For libtls, the <i>priorites</i> string is a space-separated list of parameter strings prefixed with either PROTOCOLS=, CIPHERS=, or ECDHECURVES=. These parameter strings will be passed to the functions <i>tls_config_parse_protocols</i>, <i>tls_config_set_ciphers</i>, and <i>tls_config_set_ecdhecurves</i>. Unrecognized parts of the <i>priorities</i> string will be ignored. Example: &quot;PROTOCOLS=TLSv1.3 CIPHERS=ECDHE-RSA-AES128-SHA256 ECDHECURVES=P-384&quot;.</dd> 
<dt>tls_host_override [<i>host</i>]</dt> 
<dd>By default, TLS host verification uses the host name given by the <b>host</b> command. This command allows one to use a different host name for verification. This is only useful in special cases.</dd> 
<dt>tls_min_dh_prime_bits [<i>bits</i>]</dt> 
<dd>Deprecated, use <b>tls_priorities</b> instead. Set or unset the minimum number of Diffie-Hellman (DH) prime bits accepted for TLS sessions. The default is set by the TLS library and can be selected by using an empty argument to this command. Only lower the default (for example to 512 bits) if there is no other way to make TLS work with the remote server.</dd> 
<dt>delivery <i>method</i> <i>method_arguments...</i></dt> 
<dd>How to deliver messages received from this account.</dd>
</dl> <dl> 
<dt>delivery mda <i>command</i></dt> 
<dd>Deliver the mails through a mail delivery agent (MDA). <br/> All occurrences of %F in the command will be replaced with the envelope from address of the current message (or MAILER-DAEMON if none is found). Note that this address is guaranteed to contain only letters a-z and A-Z, digits 0-9, and any of &quot;.@_-+/&quot;, even though that is only a subset of what is theoretically allowed in a mail address. Other characters, including those interpreted by the shell, are replaced with &quot;_&quot;. Nevertheless, you should put %F into single quotes: '%F'. <br/> Use &quot;delivery mda /usr/bin/procmail -f '%F' -d $USER&quot; for the procmail MDA. <br/> Use &quot;delivery mda /usr/sbin/sendmail -oi -oem -f '%F' -- $USER&quot; to let your MTA handle the mail. <br/> Use &quot;delivery mda /usr/local/bin/msmtp --host=localhost --from='%F' -- $USER@`hostname`.`dnsdomainname`&quot; to pass the mail to your MTA via SMTP. (This is what fetchmail does by default.)</dd> 
<dt>delivery maildir <i>directory</i></dt> 
<dd>Deliver the mails to the given maildir directory. The directory must exist and it must have the maildir subdirectories <i>cur</i>, <i>new</i>, and <i>tmp</i>; mpop will not create directories. This delivery type only works on file systems that support hard links.</dd> 
<dt>delivery mbox <i>mbox-file</i></dt> 
<dd>Deliver the mails to the given file in mbox format. The file will be locked with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)</b>. mpop uses the MBOXRD mbox format variant; see the documentation of the mbox format.</dd> 
<dt>delivery exchange <i>directory</i></dt> 
<dd>Deliver the mails to the given Exchange pickup directory. The directory must exist.</dd>
</dl>
<p>If the delivery method needs to parse the mail headers for an envelope from address (the mda method if the command contains %F, and the mbox method), then it needs to create a temporary file to store the mail headers (but not the body) in.</p> <dl> 
<dt>uidls_file <i>filename</i></dt> 
<dd>The file to store UIDLs in. These are needed to identify new messages. %U in the filename will be replaced by the username of the current account. %H in the filename will be replaced by the hostname of the current account. If the filename contains directories that do not exist, mpop will create them. mpop locks this file for exclusive access when accessing the associated POP3 account. <br/> The default value is &quot;~/.mpop_uidls/%U_at_%H&quot;. You can also use a single UIDLS file for multiple accounts, but then you cannot poll more than one of these accounts at the same time.</dd> 
<dt>only_new [(<i>on</i>|<i>off</i>)]</dt> 
<dd>By default, mpop processes only new messages (new messages are those that were not already successfully retrieved in an earlier session). If this option is turned off, mpop will process all messages.</dd> 
<dt>keep [(<i>on</i>|<i>off</i>)]</dt> 
<dd>Keep all mails on the POP3 server, never delete them. The default behaviour is to delete mails that have been successfully retrieved or filtered by kill filters.</dd> 
<dt>killsize (<i>off</i>|<i>size</i>)</dt> 
<dd>Mails larger than the given size will be deleted (unless the <b>keep</b> command is used, in which case they will just be skipped). The size argument must be zero or greater. If it is followed by a `k' or an `m', the size is measured in kibibytes/mebibytes instead of bytes. Note that some POP3 servers report slightly incorrect sizes for mails; see <b>NOTES</b> below. <br/> When <b>killsize</b> is set to 0 and <b>keep</b> is set to on, then all mails are marked as retrieved, but no mail gets deleted from the server. This can be used to synchronize the UID list on the client to the UID list on the server.</dd> 
<dt>skipsize (<i>off</i>|<i>size</i>)</dt> 
<dd>Mails larger than the given size will be skipped (not downloaded). The size argument must be zero or greater. If it is followed by a `k' or an `m', the size is measured in kibibytes/mebibytes instead of bytes. Note that some POP3 servers report slightly incorrect sizes for mails; see <b>NOTES</b> below.</dd> 
<dt>filter [<i>command</i>]</dt> 
<dd>Set a filter which will decide whether to retrieve, skip, or delete each mail by investigating the mail's headers. The POP3 server must support the POP3 TOP command for this to work; see option <b>--serverinfo</b> above. An empty argument disables filtering. <br/> All occurrences of %F in the command will be replaced with the envelope from address of the current message (or MAILER-DAEMON if none is found). Note that this address is guaranteed to contain only letters a-z and A-Z, digits 0-9, and any of &quot;.@_-+/&quot;, even though that is only a subset of what is theoretically allowed in a mail address. Other characters, including those interpreted by the shell, are replaced with &quot;_&quot;. Nevertheless, you should put %F into single quotes: '%F'. <br/> All occurrences of %S in the command will be replaced with the size of the current mail as reported by the POP3 server. <br/> The mail headers (plus the blank line separating the headers from the body) will be piped to the command. Based on the return code, mpop decides what to do with the mail: <br/> 0: proceed normally; no special action <br/> 1: delete the mail; do not retrieve it <br/> 2: skip the mail; do not retrieve it <br/> Return codes greater than or equal to 3 mean that an error occurred. The sysexits.h error codes may be used to give information about the kind of the error, but this is not necessary.</dd>
</dl><dl> 
<dt>received_header [(<i>on</i>|<i>off</i>)]</dt> 
<dd>Enable or disable adding a Received header. By default, mpop prepends a Received header to the mail during delivery. This is required by the RFCs if the mail is subsequently further delivered e.g. via SMTP.</dd>
</dl> <h2>FILTERING</h2>
<p>There are three filtering commands available. They will be executed in the following order: <br/> <b>killsize</b> <br/> <b>skipsize</b> <br/> <b>filter</b> <br/> If a filtering command applies to a mail, the remaining filters will not be executed.</p> <h2>EXAMPLES</h2>
<p><b>Configuration file</b></p>
<p># Example for a user configuration file ~/.mpoprc <br/> # <br/> # This file focusses on TLS, authentication, and the mail delivery method. <br/> # Features not used here include mail filtering, timeouts, SOCKS proxies, <br/> # TLS parameters, and more.</p>
<p># Set default values for all following accounts. <br/> defaults</p>
<p># Always use TLS. <br/> tls on</p>
<p># Set a list of trusted CAs for TLS. The default is to use system settings, but <br/> # you can select your own file. <br/> #tls_trust_file /etc/ssl/certs/ca-certificates.crt</p>
<p># Deliver mail to an MBOX mail file: <br/> delivery mbox ~/Mail/inbox <br/> # Deliver mail to a maildir folder: <br/> #delivery maildir ~/Mail/incoming <br/> # Deliver mail via procmail: <br/> #delivery mda &quot;/usr/bin/procmail -f '%F' -d $USER&quot; <br/> # Deliver mail via the local SMTP server: <br/> #delivery mda &quot;/usr/bin/msmtp --host=localhost --from='%F' -- $USER&quot; <br/> # Deliver mail to an Exchange pickup directory: <br/> #delivery exchange c:\exchange\pickup</p>
<p># Use an UIDLS file in ~/.local/share instead of ~/.mpop_uidls <br/> uidls_file ~/.local/share/%U_at_%H</p>
<p># A freemail service <br/> account freemail</p>
<p># Host name of the POP3 server <br/> host pop.freemail.example</p>
<p># As an alternative to tls_trust_file, you can use tls_fingerprint <br/> # to pin a single certificate. You have to update the fingerprint when the <br/> # server certificate changes, but an attacker cannot trick you into accepting <br/> # a fraudulent certificate. Get the fingerprint with <br/> # $ mpop --serverinfo --tls --tls-certcheck=off --host=pop.freemail.example <br/> #tls_fingerprint 00:11:22:33:44:55:66:77:88:99:AA:BB:CC:DD:EE:FF:00:11:22:33</p>
<p># Authentication. The password is given using one of five methods, see below. <br/> user joe.smith</p>
<p># Password method 1: Add the password to the system keyring, and let mpop get <br/> # it automatically. To set the keyring password using Gnome's libsecret: <br/> # $ secret-tool store --label=mpop \ <br/> # host pop.freemail.example \ <br/> # service pop3 \ <br/> # user joe.smith</p>
<p># Password method 2: Store the password in an encrypted file, and tell mpop <br/> # which command to use to decrypt it. This is usually used with GnuPG, as in <br/> # this example. Usually gpg-agent will ask once for the decryption password. <br/> passwordeval gpg2 --no-tty -q -d ~/.mpop-password.gpg</p>
<p># Password method 3: Store the password directly in this file. Usually it is not <br/> # a good idea to store passwords in cleartext files. If you do it anyway, at <br/> # least make sure that this file can only be read by yourself. <br/> #password secret123</p>
<p># Password method 4: Store the password in ~/.netrc. This method is probably not <br/> # relevant anymore.</p>
<p># Password method 5: Do not specify a password. Mpop will then prompt you for <br/> # it. This means you need to be able to type into a terminal when mpop runs.</p>
<p># A second mail box at the same freemail service <br/> account freemail2 : freemail <br/> user joey</p>
<p># The POP3 server of your ISP <br/> account isp <br/> host mail.isp.example <br/> auth on <br/> user 12345 <br/> # Your ISP runs SpamAssassin, so test each mail for the &quot;X-Spam-Status: Yes&quot; <br/> # header, and delete all mails with this header before downloading them. <br/> filter	if [ &quot;`grep &quot;^X-Spam-Status: Yes&quot;`&quot; ]; then exit 1; else exit 0; fi</p>
<p># Set a default account <br/> account default : freemail</p>

<p><b>Filtering with SpamAssassin</b></p>
<p>The command <b>filter &quot;/path/to/spamc -c &gt; /dev/null&quot;</b> will delete all mails that SpamAssassin thinks are spam. Since no message body is passed to SpamAssassin, you should disable all body-specific tests in the SpamAssassin configuration file; for example set <b>use_bayes 0.</b></p>
<p>If your mail provider runs SpamAssassin for you, you just have to check for the result. The following script can do that when used as an mpop filter: <br/> #!/bin/sh <br/> if [ &quot;`grep &quot;^X-Spam-Status: Yes&quot;`&quot; ]; then <br/> exit 1 # kill this message <br/> else <br/> exit 0 # proceed normally <br/> fi <br/> Since the filter command is passed to a shell, you can also use this directly: <br/> <b>filter if [ &quot;`grep &quot;^X-Spam-Status: Yes&quot;`&quot; ]; then exit 1; else exit 0; fi</b></p>

<p><b>Using mpop with Tor</b></p>
<p>Use the following settings: <br/> <b>proxy_host 127.0.0.1</b> <br/> <b>proxy_port 9050</b> <br/> <b>tls on</b> <br/> Use an IP address as proxy host name, so that mpop does not leak a DNS query when resolving it. <br/> TLS is required to prevent exit hosts from reading your POP3 session.</p>

 <h2>FILES</h2>
<dl> 
<dt>~/.mpoprc or $XDG_CONFIG_HOME/mpop/config</dt> 
<dd>Default configuration file.</dd> 
<dt>~/.mpop_uidls</dt> 
<dd>Default directory to store UIDLs files in.</dd> 
<dt>~/.netrc and SYSCONFDIR/netrc</dt> 
<dd>The netrc file contains login information. Before prompting for a password, msmtp will search it in ~/.netrc and SYSCONFDIR/netrc.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>$USER, $LOGNAME</dt> 
<dd>These variables override the user's login name. $LOGNAME is only used if $USER is unset. The user's login name is used for Received headers.</dd>
</dl> <h2>AUTHOR</h2>
<p>mpop was written by Martin Lambers &lt;marlam@marlam.de&gt; <br/> Other authors are listed in the AUTHORS file in the source distribution.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1), <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1), <b><a href="/docs/linux/man/5-netrc/">netrc</a></b>(5) or <b><a href="/docs/linux/man/1-ftp/">ftp</a></b>(1), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
