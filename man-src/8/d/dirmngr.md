---
title: "dirmngr(8)"
name: "dirmngr"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dirmngr/"
description: "dirmngr – GnuPG's network access daemon"
---

<p><b>dirmngr</b> - GnuPG's network access daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dirmngr [options] command [args]</code></pre><h2>DESCRIPTION</h2>
<p>Since version 2.1 of GnuPG, <b>dirmngr</b> takes care of accessing the OpenPGP keyservers. As with previous versions it is also used as a server for managing and downloading certificate revocation lists (CRLs) for X.509 certificates, downloading X.509 certificates, and providing access to OCSP providers. Dirmngr is invoked internally by <b>gpg</b>, <b>gpgsm</b>, or via the <b>gpg-connect-agent</b> tool.</p>

 <h2>COMMANDS</h2>
<p>Commands are not distinguished from options except for the fact that only one command is allowed.</p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and licensing information. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--help, -h</b></dt> 
<dd>Print a usage message summarizing the most useful command-line options. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--dump-options</b></dt> 
<dd>Print a list of all available options and commands. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--server</b></dt> 
<dd>Run in server mode and wait for commands on the <b>stdin</b>. The default mode is to create a socket and listen for commands there. This is only used for testing.  </dd> 
<dt><b>--daemon</b></dt> 
<dd>Run in background daemon mode and listen for commands on a socket. This is the way <b>dirmngr</b> is started on demand by the other GnuPG components. To force starting <b>dirmngr</b> it is in general best to use <b>gpgconf --launch dirmngr</b>.  </dd> 
<dt><b>--supervised</b></dt> 
<dd>Run in the foreground, sending logs to stderr, and listening on file descriptor 3, which must already be bound to a listening socket. This option is deprecated and not supported on Windows.  </dd> 
<dt><b>--list-crls</b></dt> 
<dd>List the contents of the CRL cache on <b>stdout</b>. This is probably only useful for debugging purposes.  </dd> 
<dt><b>--load-crl <i>file</i></b></dt> 
<dd>This command requires a filename as additional argument, and it will make Dirmngr try to import the CRL in <i>file</i> into it's cache. Note, that this is only possible if Dirmngr is able to retrieve the CA's certificate directly by its own means. In general it is better to use <b>gpgsm</b>'s <b>--call-dirmngr loadcrl filename</b> command so that <b>gpgsm</b> can help dirmngr.  </dd> 
<dt><b>--fetch-crl <i>url</i></b></dt> 
<dd>This command requires an URL as additional argument, and it will make dirmngr try to retrieve and import the CRL from that <i>url</i> into it's cache. This is mainly useful for debugging purposes. The <b>dirmngr-client</b> provides the same feature for a running dirmngr.  </dd> 
<dt><b>--shutdown</b></dt> 
<dd>This commands shuts down an running instance of Dirmngr. This command has currently no effect.  </dd> 
<dt><b>--flush</b></dt> 
<dd>This command removes all CRLs from Dirmngr's cache. Client requests will thus trigger reading of fresh CRLs.  </dd>
</dl>

 <h2>OPTIONS</h2>
<p>Note that all long options with the exception of <b>--options</b> and <b>--homedir</b> may also be given in the configuration file after stripping off the two leading dashes.</p>

<dl> 
<dt><b>--options <i>file</i></b></dt> 
<dd>Reads configuration from <i>file</i> instead of from the default per-user configuration file. The default configuration file is named ‘<i>dirmngr.conf</i>’ and expected in the home directory.  </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. This option is only effective when used on the command line. The default is the directory named ‘<i>.gnupg</i>’ directly below the home directory of the user unless the environment variable <b>GNUPGHOME</b> has been set in which case its value will be used. Many kinds of data are stored within this directory.   </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Outputs additional information while running. You can increase the verbosity by giving several verbose commands to <b>dirmngr</b>, such as <b>-vv</b>.   </dd> 
<dt><b>--log-file <i>file</i></b></dt> 
<dd>Append all logging output to <i>file</i>. This is very helpful in seeing what the agent actually does. Use ‘<i>socket://</i>’ to log to socket.  </dd> 
<dt><b>--compatibility-flags <i>flags</i></b></dt> 
<dd>Set compatibility flags to work around certain problems or to emulate bugs. The <i>flags</i> are given as a comma separated list of flag names and are OR-ed together. The special flag &quot;none&quot; clears the list and allows one to start over with an empty list. To get a list of available flags the sole word &quot;help&quot; can be used.  </dd> 
<dt><b>--faked-system-time <i>epoch</i></b></dt> 
<dd>This option is only useful for testing; it sets the system time back or forth to <i>epoch</i> which is the number of seconds elapsed since the year 1970. Alternatively <i>epoch</i> may be given as a full ISO time string (e.g. &quot;20070924T154812&quot;).  </dd> 
<dt><b>--debug-level <i>level</i></b></dt> 
<dd>Select the debug level for investigating problems. <i>level</i> may be a numeric value or by a keyword:  </dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No debugging at all. A value of less than 1 may be used instead of the keyword.</dd> 
<dt><b>basic</b></dt> 
<dd>Some basic debug messages. A value between 1 and 2 may be used instead of the keyword.</dd> 
<dt><b>advanced</b></dt> 
<dd>More verbose debug messages. A value between 3 and 5 may be used instead of the keyword.</dd> 
<dt><b>expert</b></dt> 
<dd>Even more detailed messages. A value between 6 and 8 may be used instead of the keyword.</dd> 
<dt><b>guru</b></dt> 
<dd>All of the debug messages you can get. A value greater than 8 may be used instead of the keyword. The creation of hash tracing files is only enabled if the keyword is used.</dd>
</dl> <p>How these messages are mapped to the actual debugging flags is not specified and may change with newer releases of this program. They are however carefully selected to best aid in debugging.</p>

<dl> 
<dt><b>--debug <i>flags</i></b></dt> 
<dd>Set debug flags. All flags are or-ed and <i>flags</i> may be given in C syntax (e.g. 0x0042) or as a comma separated list of flag names. To get a list of all supported flags the single word &quot;help&quot; can be used. This option is only useful for debugging and the behavior may change at any time without notice.  </dd> 
<dt><b>--debug-all</b></dt> 
<dd>Same as <b>--debug=0xffffffff</b>  </dd> 
<dt><b>--tls-debug <i>level</i></b></dt> 
<dd>Enable debugging of the TLS layer at <i>level</i>. The details of the debug level depend on the used TLS library and are not set in stone.  </dd> 
<dt><b>--debug-wait <i>n</i></b></dt> 
<dd>When running in server mode, wait <i>n</i> seconds before entering the actual processing loop and print the pid. This gives time to attach a debugger.  </dd> 
<dt><b>--disable-check-own-socket</b></dt> 
<dd>On some platforms <b>dirmngr</b> is able to detect the removal of its socket file and shutdown itself. This option disable this self-test for debugging purposes.  </dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--sh</b></dt> 
 
<dt><b>-c</b></dt> 
 
<dt><b>--csh</b></dt> 
<dd>Format the info output in daemon mode for use with the standard Bourne shell respective the C-shell. The default is to guess it based on the environment variable <b>SHELL</b> which is in almost all cases sufficient.  </dd> 
<dt><b>--force</b></dt> 
<dd>Enabling this option forces loading of expired CRLs; this is only useful for debugging.  </dd> 
<dt><b>--use-tor</b></dt> 
 
<dt><b>--no-use-tor</b></dt> 
<dd>The option <b>--use-tor</b> switches Dirmngr and thus GnuPG into ``Tor mode'' to route all network access via Tor (an anonymity network). Certain other features are disabled in this mode. The effect of <b>--use-tor</b> cannot be overridden by any other command or even by reloading dirmngr. The use of <b>--no-use-tor</b> disables the use of Tor. The default is to use Tor if it is available on startup or after reloading dirmngr. The test on the availability of Tor is done by trying to connect to a SOCKS proxy at either port 9050 or 9150; if another type of proxy is listening on one of these ports, you should use <b>--no-use-tor</b>.  </dd> 
<dt><b>--standard-resolver</b></dt> 
<dd>This option forces the use of the system's standard DNS resolver code. This is mainly used for debugging. Note that on Windows a standard resolver is not used and all DNS access will return the error ``Not Implemented'' if this option is used. Using this together with enabled Tor mode returns the error ``Not Enabled''.  </dd> 
<dt><b>--recursive-resolver</b></dt> 
<dd>When possible use a recursive resolver instead of a stub resolver.  </dd> 
<dt><b>--resolver-timeout <i>n</i></b></dt> 
<dd>Set the timeout for the DNS resolver to N seconds. The default are 30 seconds.  </dd> 
<dt><b>--connect-timeout <i>n</i></b></dt> 
 
<dt><b>--connect-quick-timeout <i>n</i></b></dt> 
<dd>Set the timeout for HTTP and generic TCP connection attempts to N seconds. The value set with the quick variant is used when the --quick option has been given to certain Assuan commands. The quick value is capped at the value of the regular connect timeout. The default values are 15 and 2 seconds. Note that the timeout values are for each connection attempt; the connection code will attempt to connect all addresses listed for a server.  </dd> 
<dt><b>--listen-backlog <i>n</i></b></dt> 
<dd>Set the size of the queue for pending connections. The default is 64.  </dd> 
<dt><b>--allow-version-check</b></dt> 
<dd>Allow Dirmngr to connect to <b>https://versions.gnupg.org</b> to get the list of current software versions. On debian-packaged versions, this option does nothing since software updates should be handled by the distribution. See the option <b>--query-swdb</b> of the command <b>gpgconf</b> for more details. Note, that regardless of this option a version check can always be triggered using this command:  </dd>
</dl> <pre>       gpg-connect-agent --dirmngr 'loadswdb --force' /bye</pre> 

<dl> 
<dt><b>--keyserver <i>name</i></b></dt> 
<dd>Use <i>name</i> as your keyserver. This is the server that <b>gpg</b> communicates with to receive keys, send keys, and search for keys. The format of the <i>name</i> is a URI: `scheme:[//]keyservername[:port]' The scheme is the type of keyserver: &quot;hkp&quot; for the HTTP (or compatible) keyservers or &quot;ldap&quot; for the LDAP keyservers. Note that your particular installation of GnuPG may have other keyserver types available as well. Keyserver schemes are case-insensitive. After the keyserver name, optional keyserver configuration options may be provided. These are the same as the <b>--keyserver-options</b> of <b>gpg</b>, but apply only to this particular keyserver. <p>Some keyservers synchronize with each other, so there is not always a need to send keys to more than one server. Some keyservers use round robin DNS to give a different keyserver each time you use it.</p> <p>If exactly two keyservers are configured and only one is a Tor hidden service (.onion), Dirmngr selects the keyserver to use depending on whether Tor is locally running or not. The check for a running Tor is done for each new connection.</p> <p>If no keyserver is explicitly configured, dirmngr will use the built-in default of <b>hkps://keys.openpgp.org</b>. To avoid the use of a default keyserver the value <b>none</b> can be used.</p> <p>Note that the above default is a Debian-specific choice. Upstream GnuPG prefers <b>https://keyserver.ubuntu.com</b>. See /usr/share/doc/gpgconf/NEWS.Debian.gz for more details.</p> <p>Windows users with a keyserver running on their Active Directory may use the short form <b>ldap:///</b> for <i>name</i> to access this directory.</p> <p>For accessing anonymous LDAP keyservers <i>name</i> is in general just a <b>ldaps://ldap.example.com</b>. A BaseDN parameter should never be specified. If authentication is required things are more complicated and two methods are available:</p> <p>The modern method (since version 2.2.28) is to use the very same syntax as used with the option <b>--ldapserver</b>. Please see over there for details; here is an example:</p>  </dd>
</dl> <pre>       keyserver ldap:ldap.example.com::uid=USERNAME,ou=GnuPG Users,
       dc=example,dc=com:PASSWORD::starttls</pre> <p> <br/> The other method is to use a full URL for <i>name</i>; for example:</p>
 <pre>       keyserver ldaps://ldap.example.com/????bindname=uid=USERNAME
       %2Cou=GnuPG%20Users%2Cdc=example%2Cdc=com,password=PASSWORD</pre> <p> <br/> Put this all on one line without any spaces and keep the '%2C' <br/> as given. Replace USERNAME, PASSWORD, and the 'dc' parts <br/> according to the instructions received from your LDAP <br/> administrator. Note that only simple authentication <br/> (i.e. cleartext passwords) is supported and thus using ldaps is <br/> strongly suggested (since 2.2.28 &quot;ldaps&quot; defaults to port 389 <br/> and uses STARTTLS). On Windows authentication via AD can be <br/> requested by adding <b>gpgNtds=1</b> after the fourth question <br/> mark instead of the bindname and password parameter.</p>

<dl> 
<dt><b>--nameserver <i>ipaddr</i></b></dt> 
<dd>In ``Tor mode'' Dirmngr uses a public resolver via Tor to resolve DNS names. If the default public resolver, which is <b>8.8.8.8</b>, shall not be used a different one can be given using this option. Note that a numerical IP address must be given (IPv6 or IPv4) and that no error checking is done for <i>ipaddr</i>.  </dd> 
<dt><b>--disable-ipv4</b></dt> 
 
<dt><b>--disable-ipv6</b></dt> 
<dd>Disable the use of all IPv4 or IPv6 addresses.  </dd> 
<dt><b>--disable-ldap</b></dt> 
<dd>Entirely disables the use of LDAP.  </dd> 
<dt><b>--disable-http</b></dt> 
<dd>Disable the use of HTTP to fetch CRLs. This also disables OCSP requests as a side-effect. HTTP access to keyservers and to other files will still work. This is a legacy option from a time before CRL distribution points became common; it is better to use the explicit option <b>--ignore-http-dp</b> if the goal is to avoid fetching CRLs via HTTP.  </dd> 
<dt><b>--ignore-http-dp</b></dt> 
<dd>When looking for the location of a CRL, the to be tested certificate usually contains so called CRL Distribution Point (DP) entries which are URLs describing the way to access the CRL. The first found DP entry is used. With this option all entries using the HTTP scheme are ignored when looking for a suitable DP.  </dd> 
<dt><b>--ignore-ldap-dp</b></dt> 
<dd>This is similar to <b>--ignore-http-dp</b> but ignores entries using the LDAP scheme. Both options may be combined resulting in ignoring DPs entirely.  </dd> 
<dt><b>--ignore-ocsp-service-url</b></dt> 
<dd>Ignore all OCSP URLs contained in the certificate. The effect is to force the use of the default responder.  </dd> 
<dt><b>--honor-http-proxy</b></dt> 
<dd>If the environment variable ‘<i>http_proxy</i>’ has been set, use its value to access HTTP servers. If on Windows the option is used but the environment variable is not set, the proxy settings are taken from the system.  </dd> 
<dt><b>--http-proxy <i>host</i>[:<i>port</i>]</b></dt> 
<dd>Use <i>host</i> and <i>port</i> to access HTTP servers. The use of this option overrides the environment variable ‘<i>http_proxy</i>’ regardless whether <b>--honor-http-proxy</b> has been set.   </dd> 
<dt><b>--ldap-proxy <i>host</i>[:<i>port</i>]</b></dt> 
<dd>Use <i>host</i> and <i>port</i> to connect to LDAP servers. If <i>port</i> is omitted, port 389 (standard LDAP port) is used. This overrides any specified host and port part in a LDAP URL and will also be used if host and port have been omitted from the URL.  </dd> 
<dt><b>--only-ldap-proxy</b></dt> 
<dd>Never use anything else but the LDAP &quot;proxy&quot; as configured with <b>--ldap-proxy</b>. Usually <b>dirmngr</b> tries to use other configured LDAP server if the connection using the &quot;proxy&quot; failed.   </dd> 
<dt><b>--ldapserverlist-file <i>file</i></b></dt> 
<dd>Read the list of LDAP servers to consult for CRLs and X.509 certificates from file instead of the default per-user ldap server list file. The default value for <i>file</i> is ‘<i>dirmngr_ldapservers.conf</i>’. <p>This server list file contains one LDAP server per line in the format</p> <p><b>hostname:port:username:password:base_dn:flags</b></p> <p>Lines starting with a ‘#’ are comments.</p> <p>Note that as usual all strings entered are expected to be UTF-8 encoded. Obviously this will lead to problems if the password has originally been encoded as Latin-1. There is no other solution here than to put such a password in the binary encoding into the file (i.e. non-ascii characters won't show up readable). ([The <b>gpgconf</b> tool might be helpful for frontends as it enables editing this configuration file using percent-escaped strings.])</p>   </dd> 
<dt><b>--ldapserver <i>spec</i></b></dt> 
<dd>This is an alternative way to specify LDAP servers for CRL and X.509 certificate retrieval. If this option is used the servers configured in ‘<i>dirmngr_ldapservers.conf</i>’ (or the file given by <b>--ldapserverlist-file</b>) are cleared. Note that ‘<i>dirmngr_ldapservers.conf</i>’ is not read again by a reload signal. However, <b>--ldapserver</b> options are read again. <p><i>spec</i> is either a proper LDAP URL or a colon delimited list of the form</p> <p><b>hostname:port:username:password:base_dn:flags:</b></p> <p>with an optional prefix of <b>ldap:</b> (but without the two slashes which would turn this into a proper LDAP URL). <b>flags</b> is a list of one or more comma delimited keywords:</p> </dd>
</dl> <dl> 
<dt><b>plain</b></dt> 
<dd>The default: Do not use a TLS secured connection at all; the default port is 389.</dd> 
<dt><b>starttls</b></dt> 
<dd>Use STARTTLS to secure the connection; the default port is 389.</dd> 
<dt><b>ldaptls</b></dt> 
<dd>Tunnel LDAP through a TLS connection; the default port is 636.</dd> 
<dt><b>ntds</b></dt> 
<dd>On Windows authenticate the LDAP connection using the Active Directory with the current user.</dd> 
<dt><b>areconly</b></dt> 
<dd>On Windows use only the A or AAAA record when resolving the LDAP server name.</dd>
</dl> <p>Note that in an URL style specification the scheme <b>ldaps://</b> refers to STARTTLS and _not_ to LDAP-over-TLS.</p>

<dl> 
<dt><b>--ldaptimeout <i>secs</i></b></dt> 
<dd>Specify the number of seconds to wait for an LDAP query before timing out. The default are 15 seconds. 0 will never timeout.   </dd> 
<dt><b>--add-servers</b></dt> 
<dd>This option makes dirmngr add any servers it discovers when validating certificates against CRLs to the internal list of servers to consult for certificates and CRLs. This option should in general not be used. <p>This option might be useful when trying to validate a certificate that has a CRL distribution point that points to a server that is not already listed in the ldapserverlist. Dirmngr will always go to this server and try to download the CRL, but chances are high that the certificate used to sign the CRL is located on the same server. So if dirmngr doesn't add that new server to list, it will often not be able to verify the signature of the CRL unless the <b>--add-servers</b> option is used.</p> <p>Caveat emptor: Using this option may enable denial-of-service attacks and leak search requests to unknown third parties. This is because arbitrary servers are added to the internal list of LDAP servers which in turn is used for all unspecific LDAP queries as well as a fallback for queries which did not return a result.</p>   </dd> 
<dt><b>--allow-ocsp</b></dt> 
<dd>This option enables OCSP support if requested by the client. <p>OCSP requests are rejected by default because they may violate the privacy of the user; for example it is possible to track the time when a user is reading a mail.</p>   </dd> 
<dt><b>--ocsp-responder <i>url</i></b></dt> 
<dd>Use <i>url</i> as the default OCSP Responder if the certificate does not contain information about an assigned responder. Note, that <b>--ocsp-signer</b> must also be set to a valid certificate.  </dd> 
<dt><b>--ocsp-signer <i>fpr</i>|<i>file</i></b></dt> 
<dd>Use the certificate with the fingerprint <i>fpr</i> to check the responses of the default OCSP Responder. Alternatively a filename can be given in which case the response is expected to be signed by one of the certificates described in that file. Any argument which contains a slash, dot or tilde is considered a filename. Usual filename expansion takes place: A tilde at the start followed by a slash is replaced by the content of ‘<i>HOME</i>’, no slash at start describes a relative filename which will be searched at the home directory. To make sure that the <i>file</i> is searched in the home directory, either prepend the name with &quot;./&quot; or use a name which contains a dot. <p>If a response has been signed by a certificate described by these fingerprints no further check upon the validity of this certificate is done.</p> <p>The format of the <i>FILE</i> is a list of SHA-1 fingerprint, one per line with optional colons between the bytes. Empty lines and lines prefix with a hash mark are ignored.</p>   </dd> 
<dt><b>--ocsp-max-clock-skew <i>n</i></b></dt> 
<dd>The number of seconds a skew between the OCSP responder and them local clock is accepted. Default is 600 (10 minutes).  </dd> 
<dt><b>--ocsp-max-period <i>n</i></b></dt> 
<dd>Seconds a response is at maximum considered valid after the time given in the thisUpdate field. Default is 7776000 (90 days).  </dd> 
<dt><b>--ocsp-current-period <i>n</i></b></dt> 
<dd>The number of seconds an OCSP response is considered valid after the time given in the NEXT_UPDATE datum. Default is 10800 (3 hours).   </dd> 
<dt><b>--max-replies <i>n</i></b></dt> 
<dd>Do not return more that <i>n</i> items in one query. The default is 10.  </dd> 
<dt><b>--ignore-cert-extension <i>oid</i></b></dt> 
<dd>Add <i>oid</i> to the list of ignored certificate extensions. The <i>oid</i> is expected to be in dotted decimal form, like <b>2.5.29.3</b>. This option may be used more than once. Critical flagged certificate extensions matching one of the OIDs in the list are treated as if they are actually handled and thus the certificate won't be rejected due to an unknown critical extension. Use this option with care because extensions are usually flagged as critical for a reason.  </dd> 
<dt><b>--ignore-crl-extension <i>oid</i></b></dt> 
<dd>Add <i>oid</i> to the list of ignored CRL extensions. The <i>oid</i> is expected to be in dotted decimal form. Critical flagged CRL extensions matching one of the OIDs in the list are treated as if they are actually handled and thus the certificate won't be rejected due to an unknown critical extension. Use this option with care because extensions are usually flagged as critical for a reason.  </dd> 
<dt><b>--ignore-cert <i>fpr</i>|<i>file</i></b></dt> 
<dd>Entirely ignore certificates with the fingerprint <i>fpr</i>. As an alternative to the fingerprint a filename can be given in which case all certificates described in that file are ignored. Any argument which contains a slash, dot or tilde is considered a filename. Usual filename expansion takes place: A tilde at the start followed by a slash is replaced by the content of ‘<i>HOME</i>’, no slash at start describes a relative filename which will be searched at the home directory. To make sure that the <i>file</i> is searched in the home directory, either prepend the name with &quot;./&quot; or use a name which contains a dot. The format of such a file is a list of SHA-1 fingerprint, one per line with optional colons between the bytes. Empty lines and lines prefixed with a hash mark are ignored. <p>This option is useful as a quick workaround to exclude certain certificates from the system store.</p>   </dd> 
<dt><b>--hkp-cacert <i>file</i></b></dt> 
<dd>Use the root certificates in <i>file</i> for verification of the TLS certificates used with <b>hkps</b> (keyserver access over TLS). If the file is in PEM format a suffix of <b>.pem</b> is expected for <i>file</i>. This option may be given multiple times to add more root certificates. Tilde expansion is supported. <p>If no <b>hkp-cacert</b> directive is present, dirmngr will use the system CAs.</p>  </dd>
</dl>

 <h2>EXAMPLES</h2>
<p>Here is an example on how to show dirmngr's internal table of OpenPGP keyserver addresses. The output is intended for debugging purposes and not part of a defined API.</p>
 <pre>  gpg-connect-agent --dirmngr 'keyserver --hosttable' /bye</pre> <p>To inhibit the use of a particular host you have noticed in one of the keyserver pools, you may use</p>
 <pre> gpg-connect-agent --dirmngr 'keyserver --dead pgpkeys.bnd.de' /bye</pre> <p>The description of the <b>keyserver</b> command can be printed using</p>
 <pre> gpg-connect-agent --dirmngr 'help keyserver' /bye</pre> 

 <h2>FILES</h2>
<p>Dirmngr makes use of several directories when running in daemon mode: There are a few configuration files to control the operation of dirmngr. By default they may all be found in the current home directory (see: [option --homedir]).</p>

<dl> 
<dt><b>dirmngr.conf</b></dt> 
<dd>This is the standard configuration file read by <b>dirmngr</b> on startup. It may contain any valid long option; the leading two dashes may not be entered and the option may not be abbreviated. This file is also read after a <b>SIGHUP</b> however not all options will actually have an effect. This default name may be changed on the command line (see: [option --options]). You should backup this file.  </dd> 
<dt><b>/etc/gnupg/trusted-certs</b></dt> 
<dd>This directory should be filled with certificates of Root CAs you are trusting in checking the CRLs and signing OCSP Responses. <p>Usually these are the same certificates you use with the applications making use of dirmngr. It is expected that each of these certificate files contain exactly one DER encoded certificate in a file with the suffix ‘<i>.crt</i>’ or ‘<i>.der</i>’. <b>dirmngr</b> reads those certificates on startup and when given a SIGHUP. Certificates which are not readable or do not make up a proper X.509 certificate are ignored; see the log file for details.</p> <p>Applications using dirmngr (e.g. gpgsm) can request these certificates to complete a trust chain in the same way as with the extra-certs directory (see below).</p> <p>Note that for OCSP responses the certificate specified using the option <b>--ocsp-signer</b> is always considered valid to sign OCSP requests.</p>  </dd> 
<dt><b>/etc/gnupg/extra-certs</b></dt> 
<dd>This directory may contain extra certificates which are preloaded into the internal cache on startup. Applications using dirmngr (e.g. gpgsm) can request cached certificates to complete a trust chain. This is convenient in cases you have a couple intermediate CA certificates or certificates usually used to sign OCSP responses. These certificates are first tried before going out to the net to look for them. These certificates must also be DER encoded and suffixed with ‘<i>.crt</i>’ or ‘<i>.der</i>’.  </dd> 
<dt><b>~/.gnupg/crls.d</b></dt> 
<dd>This directory is used to store cached CRLs. The ‘<i>crls.d</i>’ part will be created by dirmngr if it does not exists but you need to make sure that the upper directory exists.  </dd>
</dl>
<p>Several options control the use of trusted certificates for TLS and CRLs. Here is an Overview on the use and origin of those Root CA certificates:</p>

<dl> 
<dt><b>System</b></dt> 
<dd> <p>These System root certificates are used by: FIXME</p> <p>The origin of the system provided certificates depends on the platform. On Windows all certificates from the Windows System Stores <b>ROOT</b> and <b>CA</b> are used.</p> <p>On other platforms the certificates are read from the first file found form this list: ‘<i>/etc/ssl/ca-bundle.pem</i>’, ‘<i>/etc/ssl/certs/ca-certificates.crt</i>’, ‘<i>/etc/pki/tls/cert.pem</i>’, ‘<i>/usr/local/share/certs/ca-root-nss.crt</i>’, ‘<i>/etc/ssl/cert.pem</i>’.</p>  </dd> 
<dt><b>GnuPG</b></dt> 
<dd> <p>The GnuPG specific certificates stored in the directory ‘<i>/etc/gnupg/trusted-certs</i>’ are only used to validate CRLs.</p>   </dd> 
<dt><b>OpenPGP keyserver</b></dt> 
<dd> <p>For accessing the OpenPGP keyservers the only certificates used are those set with the configuration option <b>hkp-cacert</b>.</p>  </dd> 
<dt><b>OpenPGP keyserver pool</b></dt> 
<dd> <p>This is usually only one certificate read from the file ‘<i>/usr/share/gnupg/gnupg/sks-keyservers.netCA.pem</i>’. If this certificate exists it is used to access the special keyservers <b>hkps.pool.sks-keyservers.net</b> (or ‘<i>hkps://keys.gnupg.net</i>’).</p>  </dd>
</dl>
<p>Please note that <b>gpgsm</b> accepts Root CA certificates for its own purposes only if they are listed in its file ‘<i>trustlist.txt</i>’. <b>dirmngr</b> does not make use of this list - except FIXME.</p>

 <h2>NOTES</h2>
<p>To be able to see diagnostics it is often useful to put at least the following lines into the configuration file ‘<i>~/gnupg/dirmngr.conf</i>’:</p>
 <pre>log-file ~/dirmngr.log
verbose</pre> <p>You may want to check the log file to see whether all desired root CA certificates are correctly loaded.</p>
<p>To be able to perform OCSP requests you probably want to add the line:</p>
 <pre>allow-ocsp</pre> <p>To make sure that new options are read or that after the installation of a new GnuPG versions the right dirmngr version is running, you should kill an existing dirmngr so that a new instance is started as needed by the other components:</p>
 <pre>gpgconf --kill dirmngr</pre> <p>Direct interfaction with the dirmngr is possible by using the command</p>
 <pre>gpg-connect-agent --dirmngr</pre> <p>Enter <b>HELP</b> at the prompt to see a list of commands and enter <b>HELP</b> followed by a command name to get help on that command.</p>

 <h2>SIGNALS</h2>
<p>A running <b>dirmngr</b> may be controlled by signals, i.e. using the <b>kill</b> command to send a signal to the process.</p>
<p>Here is a list of supported signals:</p>

<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>This signal flushes all internally cached CRLs as well as any cached certificates. Then the certificate cache is reinitialized as on startup. Options are re-read from the configuration file. Instead of sending this signal it is better to use</dd>
</dl> <pre>gpgconf --reload dirmngr</pre> 
<dl> 
<dt><b>SIGTERM</b></dt> 
<dd>Shuts down the process but waits until all current requests are fulfilled. If the process has received 3 of these signals and requests are still pending, a shutdown is forced. You may also use</dd>
</dl> <pre>gpgconf --kill dirmngr</pre><p>instead of this signal</p>
<dl> 
<dt><b>SIGINT</b></dt> 
<dd>Shuts down the process immediately.   </dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>This prints some caching statistics to the log file.  </dd>
</dl>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpgsm/">gpgsm</a></b>(1), <b><a href="/docs/linux/man/1-dirmngr-client/">dirmngr-client</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
