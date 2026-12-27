---
title: "stunnel4(8)"
name: "stunnel4"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stunnel4/"
description: "stunnel – TLS offloading and load-balancing proxy"
---

<p>stunnel – TLS offloading and load-balancing proxy</p> <h2>SYNOPSIS</h2>
<ul> <li><b>Unix:</b> <b>stunnel</b> [FILE] | -fd N | -help | -version | -sockets | -options</li> <li><b>WIN32:</b> <b>stunnel</b> [ [ -install | -uninstall | -start | -stop | -reload | -reopen | -exit ] [-quiet] [FILE] ] | -help | -version | -sockets | -options</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>stunnel</b> program is designed to work as <i>TLS</i> encryption wrapper between remote clients and local (<i>inetd</i>-startable) or remote servers. The concept is that having non-TLS aware daemons running on your system you can easily set them up to communicate with clients over secure <i>TLS</i> channels.</p>
<p><b>stunnel</b> can be used to add <i>TLS</i> functionality to commonly used <i>Inetd</i> daemons like POP-2, POP-3, and IMAP servers, to standalone daemons like NNTP, SMTP and HTTP, and in tunneling PPP over network sockets without changes to the source code.</p>
<p>This product includes cryptographic software written by Eric Young (eay@cryptsoft.com)</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>FILE</b></dd>
</dl> <p>Use specified configuration file</p> <dl> 
<dt>•</dt> 
<dd><b>-fd N</b> (Unix only)</dd>
</dl> <p>Read the config file from specified file descriptor</p> <dl> 
<dt>•</dt> 
<dd><b>-help</b></dd>
</dl> <p>Print <b>stunnel</b> help menu</p> <dl> 
<dt>•</dt> 
<dd><b>-version</b></dd>
</dl> <p>Print <b>stunnel</b> version and compile time defaults</p> <dl> 
<dt>•</dt> 
<dd><b>-sockets</b></dd>
</dl> <p>Print default socket options</p> <dl> 
<dt>•</dt> 
<dd><b>-options</b></dd>
</dl> <p>Print supported TLS options</p> <dl> 
<dt>•</dt> 
<dd><b>-install</b> (Windows NT and later only)</dd>
</dl> <p>Install NT Service</p> <dl> 
<dt>•</dt> 
<dd><b>-uninstall</b> (Windows NT and later only)</dd>
</dl> <p>Uninstall NT Service</p> <dl> 
<dt>•</dt> 
<dd><b>-start</b> (Windows NT and later only)</dd>
</dl> <p>Start NT Service</p> <dl> 
<dt>•</dt> 
<dd><b>-stop</b> (Windows NT and later only)</dd>
</dl> <p>Stop NT Service</p> <dl> 
<dt>•</dt> 
<dd><b>-reload</b> (Windows NT and later only)</dd>
</dl> <p>Reload the configuration file of the running NT Service</p> <dl> 
<dt>•</dt> 
<dd><b>-reopen</b> (Windows NT and later only)</dd>
</dl> <p>Reopen the log file of the running NT Service</p> <dl> 
<dt>•</dt> 
<dd><b>-exit</b> (Win32 only)</dd>
</dl> <p>Exit an already started stunnel</p> <dl> 
<dt>•</dt> 
<dd><b>-quiet</b> (Win32 only)</dd>
</dl> <p>Don’t display any message boxes</p> <h2>CONFIGURATION FILE</h2>
<p>Each line of the configuration file can be either:</p>
<ul> <li>An empty line (ignored).</li> <li>A comment starting with `;' (ignored).</li> <li>An `option_name = option_value' pair.</li> <li>`[service_name]' indicating a start of a service definition.</li>
</ul>
<p>An address parameter of an option may be either:</p>
<ul> <li>A port number.</li> <li>A colon-separated pair of IP address (either IPv4, IPv6, or domain name) and port number.</li> <li>A Unix socket path (Unix only).</li>
</ul> <h3>GLOBAL OPTIONS</h3>
<dl> 
<dt>•</dt> 
<dd><b>chroot</b> = DIRECTORY (Unix only)</dd>
</dl> <p>directory to chroot <b>stunnel</b> process</p>
<p><b>chroot</b> keeps <b>stunnel</b> in a chrooted jail. <i>CApath</i>, <i>CRLpath</i>, <i>pid</i> and <i>exec</i> are located inside the jail and the patches have to be relative to the directory specified with <b>chroot</b>.</p>
<p>Several functions of the operating system also need their files to be located within the chroot jail, e.g.:</p>
<ul> <li>Delayed resolver typically needs /etc/nsswitch.conf and /etc/resolv.conf.</li> <li>Local time in log files needs /etc/timezone.</li> <li>Some other functions may need devices, e.g. /dev/zero or /dev/null.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>compression</b> = deflate | zlib | zstd | brotli</dd>
</dl> <p>select data compression algorithm</p>
<p>default: no compression</p>
<p>Data compression is available only for TLS 1.2 and earlier. Requires lowering <b>securityLevel</b> to 1 when compiled with <b>OpenSSL 1.1.0</b> and later.</p>
<p>The zlib, zstd, and brotli algorithms are disabled in the default OpenSSL configuration.</p>
<p>The zstd and brotli algorithms were added in <b>OpenSSL 3.2</b>.</p>
<p>Data compression poses a risk in applications that allow an attacker to inject chosen plaintext.</p>
<p>Deflate is the standard compression method as described in RFC 1951.</p>
<p><b>Warning</b>: TLS compression can enable plaintext-recovery attacks, such as CRIME, when attacker-controlled data is compressed together with secret material.</p> <dl> 
<dt>•</dt> 
<dd><b>debug</b> = [FACILITY.]LEVEL</dd>
</dl> <p>debugging level</p>
<p>Level is one of the syslog level names or numbers emerg (0), alert (1), crit (2), err (3), warning (4), notice (5), info (6), or debug (7). All logs for the specified level and all levels numerically less than it will be shown.</p>
<p>The <i>debug = debug</i> (or the equivalent &lt;debug = 7&gt;) level produces for the most verbose log output. This logging level is only meant to be understood by stunnel developers, and not by users. Please either use the debug level when requested to do so by an stunnel developer, or when you intend to get confused.</p>
<p>The default logging level is notice (5).</p>
<p>The syslog `daemon' facility will be used unless a facility name is supplied. (Facilities are not supported on Win32.)</p>
<p>Case is ignored for both facilities and levels.</p> <dl> 
<dt>•</dt> 
<dd><b>EGD</b> = EGD_PATH (Unix only)</dd>
</dl> <p>path to Entropy Gathering Daemon socket</p>
<p>Entropy Gathering Daemon socket to use to feed the <b>OpenSSL</b> random number generator.</p> <dl> 
<dt>•</dt> 
<dd><b>engine</b> = auto | ENGINE_ID</dd>
</dl> <p>select hardware or software cryptographic engine</p>
<p>default: software-only cryptography</p>
<p>See Examples section for an engine configuration to use the certificate and the corresponding private key from a cryptographic device.</p> <dl> 
<dt>•</dt> 
<dd><b>engineCtrl</b> = COMMAND[:PARAMETER]</dd>
</dl> <p>control hardware engine</p> <dl> 
<dt>•</dt> 
<dd><b>engineDefault</b> = TASK_LIST</dd>
</dl> <p>set OpenSSL tasks delegated to the current engine</p>
<p>The parameter specifies a comma-separated list of task to be delegated to the current engine.</p>
<p>The following tasks may be available, if supported by the engine: ALL, RSA, DSA, ECDH, ECDSA, DH, RAND, CIPHERS, DIGESTS, PKEY, PKEY_CRYPTO, PKEY_ASN1.</p> <dl> 
<dt>•</dt> 
<dd><b>fips</b> = yes | no</dd>
</dl> <p>enable or disable FIPS 140-2 mode.</p>
<p>This option allows you to disable entering FIPS mode if <b>stunnel</b> was compiled with FIPS 140-2 support.</p>
<p>default: no (since version 5.00)</p> <dl> 
<dt>•</dt> 
<dd><b>foreground</b> = yes | quiet | no (Unix only)</dd>
</dl> <p>foreground mode</p>
<p>Stay in foreground (don’t fork).</p>
<p>With the <i>yes</i> parameter it also logs to stderr in addition to the destinations specified with <i>syslog</i> and <i>output</i>.</p>
<p>default: background in daemon mode</p> <dl> 
<dt>•</dt> 
<dd><b>iconActive</b> = ICON_FILE (GUI only)</dd>
</dl> <p>GUI icon to be displayed when there are established connections</p>
<p>On Windows platform the parameter should be an .ico file containing a 16x16 pixel image.</p> <dl> 
<dt>•</dt> 
<dd><b>iconError</b> = ICON_FILE (GUI only)</dd>
</dl> <p>GUI icon to be displayed when no valid configuration is loaded</p>
<p>On Windows platform the parameter should be an .ico file containing a 16x16 pixel image.</p> <dl> 
<dt>•</dt> 
<dd><b>iconIdle</b> = ICON_FILE (GUI only)</dd>
</dl> <p>GUI icon to be displayed when there are no established connections</p>
<p>On Windows platform the parameter should be an .ico file containing a 16x16 pixel image.</p> <dl> 
<dt>•</dt> 
<dd><b>log</b> = append | overwrite</dd>
</dl> <p>log file handling</p>
<p>This option allows you to choose whether the log file (specified with the <i>output</i> option) is appended or overwritten when opened or re-opened.</p>
<p>default: append</p> <dl> 
<dt>•</dt> 
<dd><b>output</b> = FILE</dd>
</dl> <p>append log messages to a file</p>
<p>/dev/stdout device can be used to send log messages to the standard output (for example to log them with daemontools splogger).</p> <dl> 
<dt>•</dt> 
<dd><b>pid</b> = FILE (Unix only)</dd>
</dl> <p>pid file location</p>
<p>If the argument is empty, then no pid file will be created.</p>
<p><i>pid</i> path is relative to the <i>chroot</i> directory if specified.</p> <dl> 
<dt>•</dt> 
<dd><b>provider</b> = PROVIDER_ID</dd>
</dl> <p>Specifies the identifier of the provider to be used. PROVIDER_ID is a unique identifier referring to a specific cryptographic service provider.</p>
<p>This option requires OpenSSL 3.0 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>providerParameter</b> = PROVIDER_ID:PARAMETER=VALUE</dd>
</dl> <p>Sets a specific parameter for the given provider. PROVIDER_ID identifies the provider, PARAMETER is the parameter name, and VALUE is its value. This option allows customization of the selected cryptographic service provider’s configuration.</p>
<p>This option requires OpenSSL 3.5 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>RNDbytes</b> = BYTES</dd>
</dl> <p>bytes to read from random seed files</p> <dl> 
<dt>•</dt> 
<dd><b>RNDfile</b> = FILE</dd>
</dl> <p>path to file with random seed data</p>
<p>The OpenSSL library will use data from this file first to seed the random number generator.</p> <dl> 
<dt>•</dt> 
<dd><b>RNDoverwrite</b> = yes | no</dd>
</dl> <p>overwrite the random seed files with new random data</p>
<p>default: yes</p> <dl> 
<dt>•</dt> 
<dd><b>service</b> = SERVICE (Unix only)</dd>
</dl> <p>stunnel service name</p>
<p>The specified service name is used for syslog and as the <i>inetd</i> mode service name for TCP Wrappers. While this option can technically be specified in the service sections, it is only useful in global options.</p>
<p>default: stunnel</p> <dl> 
<dt>•</dt> 
<dd><b>setEnv</b> = VAR_NAME=VALUE</dd>
</dl> <p>Change or add an environment variable for child processes. If VAR_NAME already exists, its value will be updated; otherwise, a new variable will be created. This modification applies only to spawned child processes and does not affect the current environment.</p> <dl> 
<dt>•</dt> 
<dd><b>syslog</b> = yes | no (Unix only)</dd>
</dl> <p>enable logging via syslog</p>
<p>default: yes</p> <dl> 
<dt>•</dt> 
<dd><b>taskbar</b> = yes | no (WIN32 only)</dd>
</dl> <p>enable the taskbar icon</p>
<p>default: yes</p> <h3>SERVICE-LEVEL OPTIONS</h3>
<p>Each configuration section begins with a service name in square brackets. The service name is used for libwrap (TCP Wrappers) access control and lets you distinguish <b>stunnel</b> services in your log files.</p>
<p>Note that if you wish to run <b>stunnel</b> in <i>inetd</i> mode (where it is provided a network socket by a server such as <i>inetd</i>, <i>xinetd</i>, or <i>tcpserver</i>) then you should read the section entitled <i>INETD MODE</i> below.</p>
<dl> 
<dt>•</dt> 
<dd><b>accept</b> = [HOST:]PORT</dd>
</dl> <p>accept connections on specified address</p>
<p>If no host specified, defaults to all IPv4 addresses for the local host.</p>
<p>To listen on all IPv6 addresses use:</p>
<dl> 
 
<dd> <pre>accept = :::PORT
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>CAengine</b> = ENGINE-SPECIFIC_CA_CERTIFICATE_IDENTIFIER</dd>
</dl> <p>load a trusted CA certificate from an engine</p>
<p>The loaded CA certificates will be used with the <i>verifyChain</i> and <i>verifyPeer</i> options.</p>
<p>Multiple <i>CAengine</i> options are allowed in a single service section.</p>
<p>Currently supported engines: pkcs11, cng.</p> <dl> 
<dt>•</dt> 
<dd><b>CApath</b> = CA_DIRECTORY</dd>
</dl> <p>load trusted CA certificates from a directory</p>
<p>The loaded CA certificates will be used with the <i>verifyChain</i> and <i>verifyPeer</i> options. Note that the certificates in this directory should be named XXXXXXXX.0 where XXXXXXXX is the hash value of the DER encoded subject of the cert.</p>
<p>This parameter can also be used to provide the root CA certificate needed to validate OCSP stapling in server mode.</p>
<p>The hash algorithm has been changed in <b>OpenSSL 1.0.0</b>. It is required to c_rehash the directory on upgrade from <b>OpenSSL</b> <b>0.x.x</b> to <b>OpenSSL 1.x.x</b> or later.</p>
<p><i>CApath</i> path is relative to the <i>chroot</i> directory if specified.</p> <dl> 
<dt>•</dt> 
<dd><b>CAfile</b> = CA_FILE</dd>
</dl> <p>load trusted CA certificates from a file</p>
<p>The loaded CA certificates will be used with the <i>verifyChain</i> and <i>verifyPeer</i> options.</p>
<p>This parameter can also be used to provide the root CA certificate needed to validate OCSP stapling in server mode.</p> <dl> 
<dt>•</dt> 
<dd><b>CAstore</b> = URI_CA</dd>
</dl> <p>load trusted CA certificates from a resource specified by a URI</p>
<p>This option allows loading CA certificates from an external source supported by the <i>OSSL_STORE</i> framework, such as a PKCS#11 module (e.g., hardware token), the system certificate store, or a remote resource.</p>
<p>This option can be used independently of <i>CAfile</i> and <i>CAdir</i>, and similarly provides certificates used by <i>verifyChain</i> or <i>verifyPeer</i>, as well as for validating OCSP stapling in server mode.</p>
<p>This option requires OpenSSL 3.0 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>cert</b> = CERT_FILE | URI</dd>
</dl> <p>certificate chain file name</p>
<p>The parameter specifies the file containing certificates used by <b>stunnel</b> to authenticate itself against the remote client or server. The file should contain the whole certificate chain starting from the actual server/client certificate, and ending with the self-signed root CA certificate. The file must be either in PEM or P12 format.</p>
<p>A certificate chain is required in server mode, and optional in client mode.</p>
<p>The <b>cert</b> option may be specified multiple times. The first certificate encountered is used as the server or client certificate, while any subsequent certificates are treated as intermediate chain elements. This functionality requires OpenSSL version 1.0.2 or later.</p>
<p>This parameter is also used as the certificate identifier (PKCS#11 URI) when a hardware engine or provider is enabled.</p>
<p>Note: The provider requires OpenSSL 3.0 or later</p> <dl> 
<dt>•</dt> 
<dd><b>checkEmail</b> = EMAIL</dd>
</dl> <p>verify the email address of the end-entity (leaf) peer certificate subject</p>
<p>Certificates are accepted if no subject checks were specified, or the email address of the end-entity (leaf) peer certificate matches any of the email addresses specified with <i>checkEmail</i>.</p>
<p>Multiple <i>checkEmail</i> options are allowed in a single service section.</p>
<p>This option requires OpenSSL 1.0.2 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>checkHost</b> = HOST</dd>
</dl> <p>verify the host of the end-entity (leaf) peer certificate subject</p>
<p>Certificates are accepted if no subject checks were specified, or the host name of the end-entity (leaf) peer certificate matches any of the hosts specified with <i>checkHost</i>.</p>
<p>Multiple <i>checkHost</i> options are allowed in a single service section.</p>
<p>This option requires OpenSSL 1.0.2 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>checkIP</b> = IP</dd>
</dl> <p>verify the IP address of the end-entity (leaf) peer certificate subject</p>
<p>Certificates are accepted if no subject checks were specified, or the IP address of the end-entity (leaf) peer certificate matches any of the IP addresses specified with <i>checkIP</i>.</p>
<p>Multiple <i>checkIP</i> options are allowed in a single service section.</p>
<p>This option requires OpenSSL 1.0.2 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>ciphers</b> = CIPHER_LIST</dd>
</dl> <p>select permitted TLS ciphers (TLSv1.2 and below)</p>
<p>This option does not impact TLSv1.3 ciphersuites.</p>
<p>A colon-delimited list of the ciphers to allow in the TLS connection, for example DES-CBC3-SHA:IDEA-CBC-MD5.</p> <dl> 
<dt>•</dt> 
<dd><b>ciphersuites</b> = CIPHERSUITES_LIST</dd>
</dl> <p>select permitted TLSv1.3 ciphersuites</p>
<p>A colon-delimited list of TLSv1.3 ciphersuites names in order of preference.</p>
<p>The <i>ciphersuites</i> option ignores unknown ciphers when compiled with <b>OpenSSL 3.0</b> or later.</p>
<p>This option requires OpenSSL 1.1.1 or later.</p>
<p>default: TLS_CHACHA20_POLY1305_SHA256:TLS_AES_256_GCM_SHA384:TLS_AES_128_GCM_SHA256</p> <dl> 
<dt>•</dt> 
<dd><b>client</b> = yes | no</dd>
</dl> <p>client mode (remote service uses TLS)</p>
<p>default: no (server mode)</p> <dl> 
<dt>•</dt> 
<dd><b>config</b> = COMMAND[:PARAMETER]</dd>
</dl> <p><b>OpenSSL</b> configuration command</p>
<p>The <b>OpenSSL</b> configuration command is executed with the specified parameter. This allows any configuration commands to be invoked from the stunnel configuration file. Supported commands are described on the <i>SSL_CONF_cmd(3ssl)</i> manual page.</p>
<p>Several <i>config</i> lines can be used to specify multiple configuration commands.</p>
<p>Use <i>curves</i> option instead of enabling <i>config =</i> <i>Curves:list_curves</i> to support elliptic curves.</p>
<p>This option requires OpenSSL 1.0.2 or later.</p> <dl> 
<dt>•</dt> 
<dd><b>connect</b> = [HOST:]PORT</dd>
</dl> <p>connect to a remote address</p>
<p>If no host is specified, the host defaults to localhost.</p>
<p>Multiple <i>connect</i> options are allowed in a single service section. If host resolves to multiple addresses and/or if multiple <i>connect</i> options are specified, then the remote address is chosen using a round-robin algorithm.</p> <dl> 
<dt>•</dt> 
<dd><b>CRLpath</b> = DIRECTORY</dd>
</dl> <p>Certificate Revocation Lists directory</p>
<p>This is the directory in which <b>stunnel</b> will look for CRLs when using the <i>verifyChain</i> and <i>verifyPeer</i> options, and with <i>CRLcheckChain</i> for full-chain CRL checking. Note that the CRLs in this directory should be named XXXXXXXX.r0 where XXXXXXXX is the hash value of the CRL.</p>
<p>The hash algorithm has been changed in <b>OpenSSL 1.0.0</b>. It is required to c_rehash the directory on upgrade from <b>OpenSSL</b> <b>0.x.x</b> to <b>OpenSSL 1.x.x</b>.</p>
<p><i>CRLpath</i> path is relative to the <i>chroot</i> directory if specified.</p> <dl> 
<dt>•</dt> 
<dd><b>CRLfile</b> = CRL_FILE</dd>
</dl> <p>Certificate Revocation Lists file</p>
<p>This file contains multiple CRLs, used with the <i>verifyChain</i> and <i>verifyPeer</i> options, and with <i>CRLcheckChain</i> for full-chain CRL checking.</p> <dl> 
<dt>•</dt> 
<dd><b>CRLcheckChain</b> = yes | no</dd>
</dl> <p>check CRLs for the full peer certificate chain</p>
<p>This option requires <i>verifyChain = yes</i> and either <i>CRLfile</i> or <i>CRLpath</i>.</p>
<p>By default, CRL checking is only performed for the end-entity (leaf) peer certificate. With <i>CRLcheckChain = yes</i>, CRL checking is additionally performed for every certificate in the verified issuer chain. Full-chain mode fails closed if an applicable issuer CRL is missing, expired, or invalid.</p>
<p>For a chain such as Root CA -&gt; Intermediate CA -&gt; Leaf, an intermediate-issued CRL is needed for the leaf certificate and a root-issued CRL is needed for the intermediate certificate.</p>
<p>default: no</p> <dl> 
<dt>•</dt> 
<dd><b>curves</b> = list</dd>
</dl> <p>ECDH curves separated with `:'</p>
<p>Note: This option is supported for server mode sockets only.</p>
<p>Only a single curve name is allowed for OpenSSL older than 1.1.1.</p>
<p>To get a list of supported curves use:</p>
<dl> 
 
<dd> <pre>openssl ecparam -list_curves
    </pre> </dd>
</dl>
<p>default:</p>
<dl> 
 
<dd> <pre>X25519:P-256:X448:P-521:P-384 (OpenSSL 1.1.1 or later)
prime256v1 (OpenSSL older than 1.1.1)
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>logId</b> = TYPE</dd>
</dl> <p>connection identifier type</p>
<p>This identifier allows you to distinguish log entries generated for each of the connections.</p>
<p>Currently supported types:</p>
<dl> 
<dt>•</dt> 
<dd><i>sequential</i></dd>
</dl> <p>The numeric sequential identifier is only unique within a single instance of <b>stunnel</b>, but very compact. It is most useful for manual log analysis.</p> <dl> 
<dt>•</dt> 
<dd><i>unique</i></dd>
</dl> <p>This alphanumeric identifier is globally unique, but longer than the sequential number. It is most useful for automated log analysis.</p> <dl> 
<dt>•</dt> 
<dd><i>thread</i></dd>
</dl> <p>The operating system thread identifier is neither unique (even within a single instance of <b>stunnel</b>) nor short. It is most useful for debugging software or configuration issues.</p> <dl> 
<dt>•</dt> 
<dd><i>process</i></dd>
</dl> <p>The operating system process identifier (PID) may be useful in the inetd mode.</p> <p>default: sequential</p> <dl> 
<dt>•</dt> 
<dd><b>debug</b> = LEVEL</dd>
</dl> <p>debugging level</p>
<p>Level is a one of the syslog level names or numbers emerg (0), alert (1), crit (2), err (3), warning (4), notice (5), info (6), or debug (7). All logs for the specified level and all levels numerically less than it will be shown. The default is notice (5).</p>
<p>While the <i>debug = debug</i> or <i>debug = 7</i> level generates the most verbose output, it is only intended to be used by stunnel developers. Please only use this value if you are a developer, or you intend to send your logs to our technical support. Otherwise, the generated logs <b>will</b> be confusing.</p> <dl> 
<dt>•</dt> 
<dd><b>delay</b> = yes | no</dd>
</dl> <p>delay DNS lookup for the <i>connect</i> option</p>
<p>This option is useful for dynamic DNS, or when DNS is not available during <b>stunnel</b> startup (road warrior VPN, dial-up configurations).</p>
<p>Delayed resolver mode is automatically engaged when stunnel fails to resolve on startup any of the <i>connect</i> targets for a service.</p>
<p>Delayed resolver inflicts <i>failover = prio</i>.</p>
<p>default: no</p> <dl> 
<dt>•</dt> 
<dd><b>engineId</b> = ENGINE_ID</dd>
</dl> <p>select engine ID for the service</p> <dl> 
<dt>•</dt> 
<dd><b>engineNum</b> = ENGINE_NUMBER</dd>
</dl> <p>select engine number for the service</p>
<p>The engines are numbered starting from 1.</p> <dl> 
<dt>•</dt> 
<dd><b>exec</b> = EXECUTABLE_PATH</dd>
</dl> <p>execute a local inetd-type program</p>
<p><i>exec</i> path is relative to the <i>chroot</i> directory if specified.</p>
<p>The following environmental variables are set on Unix platforms: REMOTE_HOST, REMOTE_PORT, SSL_CLIENT_DN, SSL_CLIENT_I_DN.</p> <dl> 
<dt>•</dt> 
<dd><b>execArgs</b> = $0 $1 $2 ...</dd>
</dl> <p>arguments for <i>exec</i> including the program name ($0)</p>
<p>Quoting is currently not supported. Arguments are separated with an arbitrary amount of whitespace.</p> <dl> 
<dt>•</dt> 
<dd><b>failover</b> = rr | prio</dd>
</dl> <p>Failover strategy for multiple &quot;connect&quot; targets.</p>
<dl> 
<dt>•</dt> 
<dd><i>rr</i></dd>
</dl> <p>round robin - fair load distribution</p> <dl> 
<dt>•</dt> 
<dd><i>prio</i></dd>
</dl> <p>priority - use the order specified in config file</p> <p>default: prio</p> <dl> 
<dt>•</dt> 
<dd><b>ident</b> = USERNAME</dd>
</dl> <p>use IDENT (RFC 1413) username checking</p> <dl> 
<dt>•</dt> 
<dd><b>include</b> = DIRECTORY</dd>
</dl> <p>include all configuration file parts located in DIRECTORY</p>
<p>The files are included in the ascending alphabetical order of their names. The recommended filename convention is</p>
<p>for global options:</p>
<dl> 
 
<dd> <pre>00-global.conf
    </pre> </dd>
</dl>
<p>for local service-level options:</p>
<dl> 
 
<dd> <pre>01-service.conf
02-service.conf
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>key</b> = KEY_FILE | URI</dd>
</dl> <p>private key for the certificate specified with <i>cert</i> option</p>
<p>A private key is needed to authenticate the certificate owner. Since this file should be kept secret it should only be readable by its owner. On Unix systems you can use the following command:</p>
<dl> 
 
<dd> <pre>chmod 600 keyfile
    </pre> </dd>
</dl>
<p>This parameter is also used as the private key identifier (PKCS#11 URI) when a hardware engine or provider is enabled.</p>
<p>Note: The provider requires OpenSSL 3.0 or later</p>
<p>default: the value of the <i>cert</i> option</p> <dl> 
<dt>•</dt> 
<dd><b>libwrap</b> = yes | no</dd>
</dl> <p>Enable or disable the use of /etc/hosts.allow and /etc/hosts.deny.</p>
<p>default: no (since version 5.00)</p> <dl> 
<dt>•</dt> 
<dd><b>local</b> = HOST</dd>
</dl> <p>By default, the IP address of the outgoing interface is used as the source for remote connections. Use this option to bind a static local IP address instead.</p> <dl> 
<dt>•</dt> 
<dd><b>OCSP</b> = URL</dd>
</dl> <p>select OCSP responder for the end-entity (leaf) peer certificate verification</p> <dl> 
<dt>•</dt> 
<dd><b>OCSPaia</b> = yes | no</dd>
</dl> <p>validate certificates with their AIA OCSP responders</p>
<p>This option enables <i>stunnel</i> to validate certificates with the list of OCSP responder URLs retrieved from their AIA (Authority Information Access) extension.</p> <dl> 
<dt>•</dt> 
<dd><b>OCSPflag</b> = OCSP_FLAG</dd>
</dl> <p>specify OCSP responder flag</p>
<p>Several <i>OCSPflag</i> can be used to specify multiple flags.</p>
<p>currently supported flags: NOCERTS, NOINTERN, NOSIGS, NOCHAIN, NOVERIFY, NOEXPLICIT, NOCASIGN, NODELEGATED, NOCHECKS, TRUSTOTHER, RESPID_KEY, NOTIME</p> <dl> 
<dt>•</dt> 
<dd><b>OCSPnonce</b> = yes | no</dd>
</dl> <p>send and verify the OCSP nonce extension</p>
<p>This option protects the OCSP protocol against replay attacks. Due to its computational overhead, the nonce extension is usually only supported on internal (e.g. corporate) responders, and not on public OCSP responders.</p> <dl> 
<dt>•</dt> 
<dd><b>OCSPrequire</b> = yes | no</dd>
</dl> <p>require a conclusive OCSP response</p>
<p>Disable this option to allow a connection even though no conclusive OCSP response was retrieved from stapling and a direct request to the OCSP responder.</p>
<p>default: yes</p> <dl> 
<dt>•</dt> 
<dd><b>options</b> = SSL_OPTIONS</dd>
</dl> <p><b>OpenSSL</b> library options</p>
<p>The parameter is the <b>OpenSSL</b> option name as described in the <i>SSL_CTX_set_options(3ssl)</i> manual, but without <i>SSL_OP_</i> prefix. <i>stunnel -options</i> lists the options found to be allowed in the current combination of <i>stunnel</i> and the <i>OpenSSL</i> library used to build it.</p>
<p>Several <i>option</i> lines can be used to specify multiple options. An option name can be prepended with a dash (&quot;-&quot;) to disable the option.</p>
<p>For example, for compatibility with the erroneous Eudora TLS implementation, the following option can be used:</p>
<dl> 
 
<dd> <pre>options = DONT_INSERT_EMPTY_FRAGMENTS
    </pre> </dd>
</dl>
<p>default:</p>
<dl> 
 
<dd> <pre>options = NO_SSLv2
options = NO_SSLv3
    </pre> </dd>
</dl>
<p>Use <i>sslVersionMax</i> or <i>sslVersionMin</i> option instead of disabling specific TLS protocol versions when compiled with <b>OpenSSL</b> <b>1.1.0</b> or later.</p> <dl> 
<dt>•</dt> 
<dd><b>protocol</b> = PROTO</dd>
</dl> <p>application protocol to negotiate TLS</p>
<p>This option enables initial, protocol-specific negotiation of the TLS encryption. The <i>protocol</i> option should not be used with TLS encryption on a separate port.</p>
<p>Currently supported protocols:</p>
<dl> 
<dt>•</dt> 
<dd><i>cifs</i></dd>
</dl> <p>Proprietary (undocumented) extension of CIFS protocol implemented in Samba. Support for this extension was dropped in Samba 3.0.0.</p> <dl> 
<dt>•</dt> 
<dd><i>capwin</i></dd>
</dl> <p><a href="https://www.capwin.org/">https://www.capwin.org/</a> application support</p> <dl> 
<dt>•</dt> 
<dd><i>capwinctrl</i></dd>
</dl> <p><a href="https://www.capwin.org/">https://www.capwin.org/</a> application support</p>
<p>This protocol is only supported in client mode.</p> <dl> 
<dt>•</dt> 
<dd><i>connect</i></dd>
</dl> <p>Based on RFC 2817 - <i>Upgrading to TLS Within HTTP/1.1</i>, section 5.2 - <i>Requesting a Tunnel with CONNECT</i></p>
<p>This protocol is only supported in client mode.</p> <dl> 
<dt>•</dt> 
<dd><i>imap</i></dd>
</dl> <p>Based on RFC 2595 - <i>Using TLS with IMAP, POP3 and ACAP</i></p> <dl> 
<dt>•</dt> 
<dd><i>ldap</i></dd>
</dl> <p>Based on RFC 2830 - <i>Lightweight Directory Access Protocol (v3):</i> <i>Extension for Transport Layer Security</i></p> <dl> 
<dt>•</dt> 
<dd><i>nntp</i></dd>
</dl> <p>Based on RFC 4642 - <i>Using Transport Layer Security (TLS) with</i> <i>Network News Transfer Protocol (NNTP)</i></p>
<p>This protocol is only supported in client mode.</p> <dl> 
<dt>•</dt> 
<dd><i>pgsql</i></dd>
</dl> <p>Based on <a href="https://www.postgresql.org/docs/8.3/static/protocol-flow.html#AEN73982">https://www.postgresql.org/docs/8.3/static/protocol-flow.html#AEN73982</a></p> <dl> 
<dt>•</dt> 
<dd><i>pop3</i></dd>
</dl> <p>Based on RFC 2449 - <i>POP3 Extension Mechanism</i></p> <dl> 
<dt>•</dt> 
<dd><i>proxy</i></dd>
</dl> <p>Passing of the original client IP address with HAProxy PROXY protocol version 1 <a href="https://www.haproxy.org/download/1.8/doc/proxy-protocol.txt">https://www.haproxy.org/download/1.8/doc/proxy-protocol.txt</a></p> <dl> 
<dt>•</dt> 
<dd><i>smtp</i></dd>
</dl> <p>Based on RFC 2487 - <i>SMTP Service Extension for Secure SMTP over</i> <i>TLS</i></p> <dl> 
<dt>•</dt> 
<dd><i>socks</i></dd>
</dl> <p>SOCKS versions 4, 4a, and 5 are supported. The SOCKS protocol itself is encapsulated within TLS encryption layer to protect the final destination address.</p>
<p><a href="https://www.openssh.com/txt/socks4.protocol">https://www.openssh.com/txt/socks4.protocol</a></p>
<p><a href="https://www.openssh.com/txt/socks4a.protocol">https://www.openssh.com/txt/socks4a.protocol</a></p>
<p>The BIND command of the SOCKS protocol is not supported. The USERID parameter is ignored.</p>
<p>See Examples section for sample configuration files for VPN based on SOCKS encryption.</p> <dl> 
<dt>•</dt> 
<dd><b>protocolAuthentication</b> = AUTHENTICATION</dd>
</dl> <p>authentication type for the protocol negotiations</p>
<p>Currently, this option is only supported in the client-side `connect' and `smtp' protocols.</p>
<p>Supported authentication types for the `connect' protocol are `basic' or `ntlm'. The default `connect' authentication type is `basic'.</p>
<p>Supported authentication types for the `smtp' protocol are `plain' or `login'. The default `smtp' authentication type is `plain'.</p> <dl> 
<dt>•</dt> 
<dd><b>protocolDomain</b> = DOMAIN</dd>
</dl> <p>domain for the protocol negotiations</p>
<p>Currently, this option is only supported in the client-side `connect' protocol.</p> <dl> 
<dt>•</dt> 
<dd><b>protocolHeader</b> = HEADER</dd>
</dl> <p>header for the protocol negotiations</p>
<p>Currently, this option is only supported in the client-side `connect' protocol.</p> <dl> 
<dt>•</dt> 
<dd><b>protocolHost</b> = ADDRESS</dd>
</dl> <p>host address for the protocol negotiations</p>
<p>For the `connect' protocol negotiations, <i>protocolHost</i> specifies HOST:PORT of the final TLS server to be connected to by the proxy. The proxy server directly connected by <b>stunnel</b> must be specified with the <i>connect</i> option.</p>
<p>For the `smtp' protocol negotiations, <i>protocolHost</i> controls the client SMTP HELO/EHLO value.</p> <dl> 
<dt>•</dt> 
<dd><b>protocolPassword</b> = PASSWORD</dd>
</dl> <p>password for the protocol negotiations</p>
<p>Currently, this option is only supported in the client-side `connect' and `smtp' protocols.</p> <dl> 
<dt>•</dt> 
<dd><b>protocolUsername</b> = USERNAME</dd>
</dl> <p>username for the protocol negotiations</p>
<p>Currently, this option is only supported in the client-side `connect' and `smtp' protocols.</p> <dl> 
<dt>•</dt> 
<dd><b>PSKidentity</b> = IDENTITY</dd>
</dl> <p>PSK identity for the PSK client</p>
<p><i>PSKidentity</i> can be used on <b>stunnel</b> clients to select the PSK identity used for authentication. This option is ignored in server sections.</p>
<p>default: the first identity specified in the <i>PSKsecrets</i> file.</p> <dl> 
<dt>•</dt> 
<dd><b>PSKsecrets</b> = FILE</dd>
</dl> <p>file with PSK identities and corresponding keys</p>
<p>Each line of the file in the following format:</p>
<dl> 
 
<dd> <pre>IDENTITY:KEY
    </pre> </dd>
</dl>
<p>Hexadecimal keys are automatically converted to binary form. Keys are required to be at least 16 bytes long, which implies at least 32 characters for hexadecimal keys. The file should neither be world-readable nor world-writable.</p> <dl> 
<dt>•</dt> 
<dd><b>pty</b> = yes | no (Unix only)</dd>
</dl> <p>allocate a pseudoterminal for `exec' option</p> <dl> 
<dt>•</dt> 
<dd><b>redirect</b> = [HOST:]PORT</dd>
</dl> <p>redirect TLS client connections on certificate-based authentication failures</p>
<p>This option only works in server mode. Some protocol negotiations are also incompatible with the <i>redirect</i> option.</p> <dl> 
<dt>•</dt> 
<dd><b>renegotiation</b> = yes | no</dd>
</dl> <p>support TLS renegotiation</p>
<p>Applications of the TLS renegotiation include some authentication scenarios, or re-keying long lasting connections.</p>
<p>On the other hand this feature can facilitate a trivial CPU-exhaustion DoS attack:</p>
<p><a href="https://vincent.bernat.im/en/blog/2011-ssl-dos-mitigation.html">https://vincent.bernat.im/en/blog/2011-ssl-dos-mitigation.html</a></p>
<p>Please note that disabling TLS renegotiation does not fully mitigate this issue.</p>
<p>default: yes (if supported by <b>OpenSSL</b>)</p> <dl> 
<dt>•</dt> 
<dd><b>reset</b> = yes | no</dd>
</dl> <p>attempt to use the TCP RST flag to indicate an error</p>
<p>This option is not supported on some platforms.</p>
<p>default: yes</p> <dl> 
<dt>•</dt> 
<dd><b>retry</b> = yes | no | DELAY</dd>
</dl> <p>reconnect a connect+exec section after it was disconnected</p>
<p>The DELAY value specifies the number of milliseconds before retrying. &quot;retry = yes&quot; has the same effect as &quot;retry = 1000&quot;.</p>
<p>default: no</p> <dl> 
<dt>•</dt> 
<dd><b>securityLevel</b> = LEVEL</dd>
</dl> <p>set the security level</p>
<p>The meaning of each level is described below:</p>
<dl> 
<dt>•</dt> 
<dd>level 0</dd>
</dl> <p>Everything is permitted.</p> <dl> 
<dt>•</dt> 
<dd>level 1</dd>
</dl> <p>The security level corresponds to a minimum of 80 bits of security. Any parameters offering below 80 bits of security are excluded. As a result RSA, DSA and DH keys shorter than 1024 bits and ECC keys shorter than 160 bits are prohibited. All export cipher suites are prohibited since they all offer less than 80 bits of security. SSL version 2 is prohibited. Any cipher suite using MD5 for the MAC is also prohibited. Additionally, SSLv3, TLS 1.0, TLS 1.1 are all disabled for OpenSSL 3.0 and later.</p> <dl> 
<dt>•</dt> 
<dd>level 2</dd>
</dl> <p>Security level set to 112 bits of security. As a result RSA, DSA and DH keys shorter than 2048 bits and ECC keys shorter than 224 bits are prohibited. In addition to the level 1 exclusions any cipher suite using RC4 is also prohibited. Compression is disabled. SSL version 3 is also not allowed for OpenSSL older than 3.0.</p> <dl> 
<dt>•</dt> 
<dd>level 3</dd>
</dl> <p>Security level set to 128 bits of security. As a result RSA, DSA and DH keys shorter than 3072 bits and ECC keys shorter than 256 bits are prohibited. In addition to the level 2 exclusions cipher suites not offering forward secrecy are prohibited. Session tickets are disabled. TLS versions below 1.1 are not permitted for OpenSSL older than 3.0.</p> <dl> 
<dt>•</dt> 
<dd>level 4</dd>
</dl> <p>Security level set to 192 bits of security. As a result RSA, DSA and DH keys shorter than 7680 bits and ECC keys shorter than 384 bits are prohibited. Cipher suites using SHA1 for the MAC are prohibited. TLS versions below 1.2 are not permitted for OpenSSL older than 3.0.</p> <dl> 
<dt>•</dt> 
<dd>level 5</dd>
</dl> <p>Security level set to 256 bits of security. As a result RSA, DSA and DH keys shorter than 15360 bits and ECC keys shorter than 512 bits are prohibited.</p> <dl> 
<dt>•</dt> 
<dd>default: 2</dd>
</dl>
<p>The <i>securityLevel</i> option is only available when compiled with <b>OpenSSL 1.1.0</b> and later.</p> <dl> 
<dt>•</dt> 
<dd><b>requireCert</b> = yes | no</dd>
</dl> <p>require a client certificate for <i>verifyChain</i> or <i>verifyPeer</i></p>
<p>With <i>requireCert</i> set to <i>no</i>, the <b>stunnel</b> server accepts client connections that did not present a certificate.</p>
<p>Both <i>verifyChain = yes</i> and <i>verifyPeer = yes</i> imply <i>requireCert = yes</i>.</p>
<p>default: no</p> <dl> 
<dt>•</dt> 
<dd><b>setgid</b> = GROUP (Unix only)</dd>
</dl> <p>Unix group id</p>
<p>As a global option: setgid() to the specified group in daemon mode and clear all other groups.</p>
<p>As a service-level option: set the group of the Unix socket specified with &quot;accept&quot;.</p> <dl> 
<dt>•</dt> 
<dd><b>setuid</b> = USER (Unix only)</dd>
</dl> <p>Unix user id</p>
<p>As a global option: setuid() to the specified user in daemon mode.</p>
<p>As a service-level option: set the owner of the Unix socket specified with &quot;accept&quot;.</p> <dl> 
<dt>•</dt> 
<dd><b>sessionCacheSize</b> = NUM_ENTRIES</dd>
</dl> <p>session cache size</p>
<p><i>sessionCacheSize</i> specifies the maximum number of the internal session cache entries.</p>
<p>The value of 0 can be used for unlimited size. It is not recommended for production use due to the risk of a memory exhaustion DoS attack.</p> <dl> 
<dt>•</dt> 
<dd><b>sessionCacheTimeout</b> = TIMEOUT</dd>
</dl> <p>session cache timeout</p>
<p>This is the number of seconds to keep cached TLS sessions.</p> <dl> 
<dt>•</dt> 
<dd><b>sessionResume</b> = yes | no</dd>
</dl> <p>allow or disallow session resumption</p>
<p>default: yes</p> <dl> 
<dt>•</dt> 
<dd><b>sessiond</b> = HOST:PORT</dd>
</dl> <p>address of sessiond TLS cache server</p> <dl> 
<dt>•</dt> 
<dd><b>sni</b> = SERVICE_NAME:SERVER_NAME_PATTERN (server mode)</dd>
</dl> <p>Use the service as a secondary service (a name-based virtual server) for Server Name Indication TLS extension (RFC 3546).</p>
<p><i>SERVICE_NAME</i> specifies the primary service that accepts client connections with the <i>accept</i> option. <i>SERVER_NAME_PATTERN</i> specifies the host name to be redirected. The pattern may start with the `*' character, e.g. `*.example.com'. Multiple secondary services are normally specified for a single primary service. The <i>sni</i> option can also be specified more than once within a single secondary service.</p>
<p>This service, as well as the primary service, may not be configured in client mode.</p>
<p>The <i>connect</i> option of the secondary service is ignored when the <i>protocol</i> option is specified, as <i>protocol</i> connects to the remote host before TLS handshake.</p>
<p>Libwrap checks (Unix only) are performed twice: with the primary service name after TCP connection is accepted, and with the secondary service name during the TLS handshake.</p>
<p>The <i>sni</i> option is only available when compiled with <b>OpenSSL 1.0.0</b> and later.</p> <dl> 
<dt>•</dt> 
<dd><b>sni</b> = SERVER_NAME (client mode)</dd>
</dl> <p>Use the parameter as the value of TLS Server Name Indication (RFC 3546) extension.</p>
<p>Empty SERVER_NAME disables sending the SNI extension.</p>
<p>The <i>sni</i> option is only available when compiled with <b>OpenSSL 1.0.0</b> and later.</p> <dl> 
<dt>•</dt> 
<dd><b>socket</b> = a|l|r:OPTION=VALUE[:VALUE]</dd>
</dl> <p>Set an option on the accept/local/remote socket</p>
<p>The values for the linger option are l_onof:l_linger. The values for the time are tv_sec:tv_usec.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>socket = l:SO_LINGER=1:60
    set one minute timeout for closing local socket
socket = r:SO_OOBINLINE=yes
    place out-of-band data directly into the
    receive data stream for remote sockets
socket = a:SO_REUSEADDR=no
    disable address reuse (enabled by default)
socket = a:SO_BINDTODEVICE=lo
    only accept connections on loopback interface
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>sslVersion</b> = SSL_VERSION</dd>
</dl> <p>select the TLS protocol version</p>
<p>Supported versions: all, SSLv2, SSLv3, TLSv1, TLSv1.1, TLSv1.2, TLSv1.3</p>
<p>Availability of specific protocols depends on the linked OpenSSL library. Older versions of OpenSSL do not support TLSv1.1, TLSv1.2 and TLSv1.3. Newer versions of OpenSSL do not support SSLv2.</p>
<p>Obsolete SSLv2 and SSLv3 are currently disabled by default.</p>
<p>Setting the option</p>
<dl> 
 
<dd> <pre>sslVersion = SSL_VERSION
    </pre> </dd>
</dl>
<p>is equivalent to options</p>
<dl> 
 
<dd> <pre>sslVersionMax = SSL_VERSION
sslVersionMin = SSL_VERSION
    </pre> </dd>
</dl>
<p>when compiled with <b>OpenSSL 1.1.0</b> and later.</p> <dl> 
<dt>•</dt> 
<dd><b>sslVersionMax</b> = SSL_VERSION</dd>
</dl> <p>maximum supported protocol versions</p>
<p>Supported versions: all, SSLv3, TLSv1, TLSv1.1, TLSv1.2, TLSv1.3</p>
<p><i>all</i> enable protocol versions up to the highest version supported by the linked OpenSSL library.</p>
<p>Availability of specific protocols depends on the linked OpenSSL library.</p>
<p>The <i>sslVersionMax</i> option is only available when compiled with <b>OpenSSL 1.1.0</b> and later.</p>
<p>default: all</p> <dl> 
<dt>•</dt> 
<dd><b>sslVersionMin</b> = SSL_VERSION</dd>
</dl> <p>minimum supported protocol versions</p>
<p>Supported versions: all, SSLv3, TLSv1, TLSv1.1, TLSv1.2, TLSv1.3</p>
<p><i>all</i> enable protocol versions down to the lowest version supported by the linked OpenSSL library.</p>
<p>Availability of specific protocols depends on the linked OpenSSL library.</p>
<p>The <i>sslVersionMin</i> option is only available when compiled with <b>OpenSSL 1.1.0</b> and later.</p>
<p>default: TLSv1</p> <dl> 
<dt>•</dt> 
<dd><b>stack</b> = BYTES (except for FORK model)</dd>
</dl> <p>CPU stack size of created threads</p>
<p>Excessive thread stack size increases virtual memory usage. Insufficient thread stack size may cause application crashes.</p>
<p>default: 65536 bytes (sufficient for all platforms we tested)</p> <dl> 
<dt>•</dt> 
<dd><b>ticketKeySecret</b> = SECRET</dd>
</dl> <p>hexadecimal symmetric key used for session ticket confidentiality protection</p>
<p>Session tickets defined in RFC 5077 provide an enhanced session resumption capability, where the server-side caching is not required to maintain per session state.</p>
<p>Combining <i>ticketKeySecret</i> and <i>ticketMacSecret</i> options allow to resume a negotiated session on other cluster nodes, or to resume a negotiated session after server restart.</p>
<p>The key is required to be either 16 or 32 bytes long, which implies exactly 32 or 64 hexadecimal digits. Colons may optionally be used between two-character hexadecimal bytes.</p>
<p>This option only works in server mode.</p>
<p>The <i>ticketKeySecret</i> option is only available when compiled with <b>OpenSSL 1.0.0</b> and later.</p>
<p>Disabling <i>NO_TICKET</i> option is required for the ticket support in OpenSSL older than 1.1.1, but note that this option is incompatible with the <i>redirect</i> option.</p> <dl> 
<dt>•</dt> 
<dd><b>ticketMacSecret</b> = SECRET</dd>
</dl> <p>hexadecimal symmetric key used for session ticket integrity protection</p>
<p>The key is required to be either 16 or 32 bytes long, which implies exactly 32 or 64 hexadecimal digits. Colons may optionally be used between two-character hexadecimal bytes.</p>
<p>This option only works in server mode.</p>
<p>The <i>ticketMacSecret</i> option is only available when compiled with <b>OpenSSL 1.0.0</b> and later.</p> <dl> 
<dt>•</dt> 
<dd><b>TIMEOUTbusy</b> = SECONDS</dd>
</dl> <p>time to wait for expected data</p> <dl> 
<dt>•</dt> 
<dd><b>TIMEOUTclose</b> = SECONDS</dd>
</dl> <p>time to wait for close_notify (set to 0 for buggy MSIE)</p> <dl> 
<dt>•</dt> 
<dd><b>TIMEOUTconnect</b> = SECONDS</dd>
</dl> <p>time to wait to connect a remote host</p> <dl> 
<dt>•</dt> 
<dd><b>TIMEOUTidle</b> = SECONDS</dd>
</dl> <p>time to keep an idle connection</p> <dl> 
<dt>•</dt> 
<dd><b>TIMEOUTocsp</b> = SECONDS</dd>
</dl> <p>time to wait to connect an OCSP responder</p> <dl> 
<dt>•</dt> 
<dd><b>transport</b> = tcp | udp</dd>
</dl> <p>select transport protocol</p>
<p>Supported values:</p>
<dl> 
<dt>•</dt> 
<dd><i>tcp</i></dd>
</dl> <p>Use standard TLS over TCP (default).</p> <dl> 
<dt>•</dt> 
<dd><i>udp</i></dd>
</dl> <p>Use DTLS over UDP.</p>
<p>Each datagram opens a new logical connection within the service. The server uses a different connected socket per client, and DTLS cookies protect against DDoS reflection attacks.</p> <p>default: tcp</p> <dl> 
<dt>•</dt> 
<dd><b>transparent</b> = none | source | destination | both (Unix only)</dd>
</dl> <p>enable transparent proxy support on selected platforms</p>
<p>Supported values:</p>
<dl> 
<dt>•</dt> 
<dd><i>none</i></dd>
</dl> <p>Disable transparent proxy support. This is the default.</p> <dl> 
<dt>•</dt> 
<dd><i>source</i></dd>
</dl> <p>Re-write the address to appear as if a wrapped daemon is connecting from the TLS client machine instead of the machine running <b>stunnel</b>.</p>
<p>This option is currently available in:</p>
<dl> 
<dt>•</dt> 
<dd>Remote mode (<i>connect</i> option) on <i>Linux &gt;=2.6.28</i></dd>
</dl> <p>This configuration requires <b>stunnel</b> to be executed as root and without the <i>setuid</i> option.</p>
<p>This configuration requires the following setup for iptables and routing (possibly in /etc/rc.local or equivalent file):</p>
<dl> 
 
<dd> <pre>iptables -t mangle -N DIVERT
iptables -t mangle -A PREROUTING -p tcp -m socket -j DIVERT
iptables -t mangle -A DIVERT -j MARK --set-mark 1
iptables -t mangle -A DIVERT -j ACCEPT
ip rule add fwmark 1 lookup 100
ip route add local 0.0.0.0/0 dev lo table 100
echo 0 &gt;/proc/sys/net/ipv4/conf/lo/rp_filter
    </pre> </dd>
</dl>
<p><b>stunnel</b> must also to be executed as root and without the <i>setuid</i> option.</p> <dl> 
<dt>•</dt> 
<dd>Remote mode (<i>connect</i> option) on <i>Linux 2.2.x</i></dd>
</dl> <p>This configuration requires the kernel to be compiled with the <i>transparent proxy</i> option. Connected service must be installed on a separate host. Routing towards the clients has to go through the <b>stunnel</b> box.</p>
<p><b>stunnel</b> must also to be executed as root and without the <i>setuid</i> option.</p> <dl> 
<dt>•</dt> 
<dd>Remote mode (<i>connect</i> option) on <i>FreeBSD &gt;=8.0</i></dd>
</dl> <p>This configuration requires additional firewall and routing setup. <b>stunnel</b> must also to be executed as root and without the <i>setuid</i> option.</p> <dl> 
<dt>•</dt> 
<dd>Local mode (<i>exec</i> option)</dd>
</dl> <p>This configuration works by pre-loading the <i>libstunnel.so</i> shared library. _RLD_LIST environment variable is used on Tru64, and LD_PRELOAD variable on other platforms.</p> <dl> 
<dt>•</dt> 
<dd><i>destination</i></dd>
</dl> <p>The original destination is used instead of the <i>connect</i> option.</p>
<p>A service section for transparent destination may look like this:</p>
<dl> 
 
<dd> <pre>[transparent]
client = yes
accept = &lt;stunnel_port&gt;
transparent = destination
    </pre> </dd>
</dl>
<p>This configuration requires iptables setup to work, possibly in /etc/rc.local or equivalent file.</p>
<p>For a connect target installed on the same host:</p>
<dl> 
 
<dd> <pre>/sbin/iptables -t nat -I OUTPUT -p tcp --dport &lt;redirected_port&gt; \
    -m ! --uid-owner &lt;stunnel_user_id&gt; \
    -j DNAT --to-destination &lt;local_ip&gt;:&lt;stunnel_port&gt;
    </pre> </dd>
</dl>
<p>For a connect target installed on a remote host:</p>
<dl> 
 
<dd> <pre>/sbin/iptables -I INPUT -i eth0 -p tcp --dport &lt;stunnel_port&gt; -j ACCEPT
/sbin/iptables -t nat -I PREROUTING -p tcp --dport &lt;redirected_port&gt; \
    -i eth0 -j DNAT --to-destination &lt;local_ip&gt;:&lt;stunnel_port&gt;
    </pre> </dd>
</dl>
<p>The transparent destination option is currently only supported on Linux.</p> <dl> 
<dt>•</dt> 
<dd><i>both</i></dd>
</dl> <p>Use both <i>source</i> and <i>destination</i> transparent proxy.</p> <p>Two legacy options are also supported for backward compatibility:</p>
<dl> 
<dt>•</dt> 
<dd><i>yes</i></dd>
</dl> <p>This option has been renamed to <i>source</i>.</p> <dl> 
<dt>•</dt> 
<dd><i>no</i></dd>
</dl> <p>This option has been renamed to <i>none</i>.</p> <dl> 
<dt>•</dt> 
<dd><b>verify</b> = LEVEL</dd>
</dl> <p>verify the peer certificate</p>
<p>This option is obsolete and should be replaced with the <i>verifyChain</i> and <i>verifyPeer</i> options.</p>
<dl> 
<dt>•</dt> 
<dd>level 0</dd>
</dl> <p>Request and ignore the peer certificate chain.</p> <dl> 
<dt>•</dt> 
<dd>level 1</dd>
</dl> <p>Verify the peer certificate chain if present.</p> <dl> 
<dt>•</dt> 
<dd>level 2</dd>
</dl> <p>Verify the peer certificate chain.</p> <dl> 
<dt>•</dt> 
<dd>level 3</dd>
</dl> <p>Verify the peer certificate chain and the end-entity (leaf) peer certificate against a locally installed certificate.</p> <dl> 
<dt>•</dt> 
<dd>level 4</dd>
</dl> <p>Ignore the peer certificate chain and only verify the end-entity (leaf) peer certificate against a locally installed certificate.</p> <dl> 
<dt>•</dt> 
<dd>default</dd>
</dl> <p>No verify.</p> <dl> 
<dt>•</dt> 
<dd><b>verifyChain</b> = yes | no</dd>
</dl> <p>verify the peer certificate chain starting from the root CA</p>
<p>For server certificate verification it is essential to also require a specific certificate with <i>checkHost</i> or <i>checkIP</i>.</p>
<p>The self-signed root CA certificate needs to be stored either in the file specified with <i>CAfile</i>, or in the directory specified with <i>CApath</i>.</p>
<p>default: no</p> <dl> 
<dt>•</dt> 
<dd><b>verifyPeer</b> = yes | no</dd>
</dl> <p>verify the end-entity (leaf) peer certificate</p>
<p>The end-entity (leaf) peer certificate needs to be stored either in the file specified with <i>CAfile</i>, or in the directory specified with <i>CApath</i>.</p>
<p>default: no</p> <h2>RETURN VALUE</h2>
<p><b>stunnel</b> returns zero on success, non-zero on error.</p> <h2>SIGNALS</h2>
<p>The following signals can be used to control <b>stunnel</b> in Unix environment:</p>
<dl> 
<dt>•</dt> 
<dd>SIGHUP</dd>
</dl> <p>Force a reload of the configuration file.</p>
<p>Some global options will not be reloaded:</p>
<ul> <li>chroot</li> <li>foreground</li> <li>pid</li> <li>setgid</li> <li>setuid</li>
</ul>
<p>The use of the `setuid' option will also prevent <b>stunnel</b> from binding to privileged (&lt;1024) ports during configuration reloading.</p>
<p>When the `chroot' option is used, <b>stunnel</b> will look for all its files (including the configuration file, certificates, the log file and the pid file) within the chroot jail.</p> <dl> 
<dt>•</dt> 
<dd>SIGUSR1</dd>
</dl> <p>Close and reopen the <b>stunnel</b> log file. This function can be used for log rotation.</p> <dl> 
<dt>•</dt> 
<dd>SIGUSR2</dd>
</dl> <p>Log the list of active connections.</p> <dl> 
<dt>•</dt> 
<dd>SIGTERM, SIGQUIT, SIGINT</dd>
</dl> <p>Shut <b>stunnel</b> down.</p> <p>The result of sending any other signals to the server is undefined.</p> <h2>EXAMPLES</h2>
<p>In order to provide TLS encapsulation to your local <i>imapd</i> service, use:</p>
<dl> 
 
<dd> <pre>[imapd]
accept = 993
exec = /usr/sbin/imapd
execArgs = imapd
    </pre> </dd>
</dl>
<p>or in remote mode:</p>
<dl> 
 
<dd> <pre>[imapd]
accept = 993
connect = 143
    </pre> </dd>
</dl>
<p>In order to let your local e-mail client connect to a TLS-enabled <i>imapd</i> service on another server, configure the e-mail client to connect to localhost on port 119 and use:</p>
<dl> 
 
<dd> <pre>[imap]
client = yes
accept = 143
connect = servername:993
    </pre> </dd>
</dl>
<p>If you want to provide tunneling to your <i>pppd</i> daemon on port 2020, use something like:</p>
<dl> 
 
<dd> <pre>[vpn]
accept = 2020
exec = /usr/sbin/pppd
execArgs = pppd local
pty = yes
    </pre> </dd>
</dl>
<p>If you want to use <b>stunnel</b> in <i>inetd</i> mode to launch your imapd process, you’d use this <i>stunnel.conf</i>. Note there must be no <i>[service_name]</i> section.</p>
<dl> 
 
<dd> <pre>exec = /usr/sbin/imapd
execArgs = imapd
    </pre> </dd>
</dl>
<p>To setup SOCKS VPN configure the following client service:</p>
<dl> 
 
<dd> <pre>[socks_client]
client = yes
accept = 127.0.0.1:1080
connect = vpn_server:9080
verifyPeer = yes
CAfile = stunnel.pem
    </pre> </dd>
</dl>
<p>The corresponding configuration on the vpn_server host:</p>
<dl> 
 
<dd> <pre>[socks_server]
protocol = socks
accept = 9080
cert = stunnel.pem
key = stunnel.key
    </pre> </dd>
</dl>
<p>Now test your configuration on the client machine with:</p>
<dl> 
 
<dd> <pre>curl --socks4a localhost http://www.example.com/
    </pre> </dd>
</dl>
<p>An example server mode SNI configuration:</p>
<dl> 
 
<dd> <pre>[virtual]
; primary service
accept = 443
cert =  default.pem
connect = default.internal.mydomain.com:8080
[sni1]
; secondary service 1
sni = virtual:server1.mydomain.com
cert = server1.pem
connect = server1.internal.mydomain.com:8081
[sni2]
; secondary service 2
sni = virtual:server2.mydomain.com
cert = server2.pem
connect = server2.internal.mydomain.com:8082
verifyPeer = yes
CAfile = server2-allowed-clients.pem
    </pre> </dd>
</dl>
<p>An example of advanced engine configuration allows for authentication with private keys stored in the Windows certificate store (Windows only). With the CAPI engine you don’t need to manually select the client key to use. The client key is automatically selected based on the list of CAs trusted by the server.</p>
<dl> 
 
<dd> <pre>engine = capi
[service]
engineId = capi
client = yes
accept = 127.0.0.1:8080
connect = example.com:8443
    </pre> </dd>
</dl>
<p>An example of advanced engine configuration to use the certificate and the corresponding private key from a pkcs11 engine:</p>
<dl> 
 
<dd> <pre>engine = pkcs11
engineCtrl = MODULE_PATH:opensc-pkcs11.so
engineCtrl = PIN:123456
[service]
engineId = pkcs11
client = yes
accept = 127.0.0.1:8080
connect = example.com:843
cert = pkcs11:token=MyToken;object=MyCert
key = pkcs11:token=MyToken;object=MyKey
    </pre> </dd>
</dl>
<p>An example of advanced engine configuration to use the certificate and the corresponding private key from a SoftHSM token:</p>
<dl> 
 
<dd> <pre>engine = pkcs11
engineCtrl = MODULE_PATH:softhsm2.dll
engineCtrl = PIN:12345
[service]
engineId = pkcs11
client = yes
accept = 127.0.0.1:8080
connect = example.com:843
cert = pkcs11:token=MyToken;object=KeyCert
    </pre> </dd>
</dl>
<p>An example of advanced provider configuration to use the certificate and the corresponding private key from a `pkcs11prov` provider:</p>
<p>Note: requires OpenSSL 3.0 or later</p>
<dl> 
 
<dd> <pre>setEnv = PKCS11_MODULE_PATH=opensc-pkcs11.dll
setEnv = PKCS11_PIN:123456
provider = pkcs11prov
[service]
client = yes
accept = 127.0.0.1:8080
connect = example.com:843
cert = pkcs11:token=MyToken;object=MyCert
key = pkcs11:token=MyToken;object=MyKey
    </pre> </dd>
</dl>
<p>Note: requires OpenSSL 3.5 or later</p>
<dl> 
 
<dd> <pre>provider = pkcs11prov
providerParameter = pkcs11prov:pkcs11_module=opensc-pkcs11.dll
providerParameter = pkcs11prov:pin=123456
[service]
client = yes
accept = 127.0.0.1:8080
connect = example.com:843
cert = pkcs11:token=MyToken;object=MyCert
key = pkcs11:token=MyToken;object=MyKey
    </pre> </dd>
</dl>
<p>On Windows, the PKCS#11 library must be placed in the `ossl-modules` directory, or a full absolute path must be provided in `PKCS11_MODULE_PATH` or `pkcs11_module` parameter.</p> <h2>NOTES</h2> <h3>RESTRICTIONS</h3>
<p><b>stunnel</b> cannot be used for the FTP daemon because of the nature of the FTP protocol which utilizes multiple ports for data transfers. There are available TLS-enabled versions of FTP and telnet daemons, however.</p> <h3>INETD MODE</h3>
<p>The most common use of <b>stunnel</b> is to listen on a network port and establish communication with either a new port via the connect option, or a new program via the <i>exec</i> option. However there is a special case when you wish to have some other program accept incoming connections and launch <b>stunnel</b>, for example with <i>inetd</i>, <i>xinetd</i>, or <i>tcpserver</i>.</p>
<p>For example, if you have the following line in <i>inetd.conf</i>:</p>
<dl> 
 
<dd> <pre>imaps stream tcp nowait root @bindir@/stunnel stunnel @sysconfdir@/stunnel/imaps.conf
    </pre> </dd>
</dl>
<p>In these cases, the <i>inetd</i>-style program is responsible for binding a network socket (<i>imaps</i> above) and handing it to <b>stunnel</b> when a connection is received. Thus you do not want <b>stunnel</b> to have any <i>accept</i> option. All the <i>Service Level Options</i> should be placed in the global options section, and no <i>[service_name]</i> section will be present. See the <i>EXAMPLES</i> section for example configurations.</p> <h3>CERTIFICATES</h3>
<p>Each TLS-enabled daemon needs to present a valid X.509 certificate to the peer. It also needs a private key to decrypt the incoming data. The easiest way to obtain a certificate and a key is to generate them with the free <b>OpenSSL</b> package. You can find more information on certificates generation on pages listed below.</p>
<p>The <i>.pem</i> file should contain the unencrypted private key and a signed certificate (not certificate request). So the file should look like this:</p>
<dl> 
 
<dd> <pre>-----BEGIN RSA PRIVATE KEY-----
[encoded key]
-----END RSA PRIVATE KEY-----
-----BEGIN CERTIFICATE-----
[encoded certificate]
-----END CERTIFICATE-----
    </pre> </dd>
</dl> <h3>RANDOMNESS</h3>
<p><b>stunnel</b> needs to seed the PRNG (pseudo-random number generator) in order for TLS to use good randomness. The following sources are loaded in order until sufficient random data has been gathered:</p>
<ul> <li>The file specified with the <i>RNDfile</i> flag.</li> <li>The file specified by the RANDFILE environment variable, if set.</li> <li>The file .rnd in your home directory, if RANDFILE not set.</li> <li>The file specified with `--with-random' at compile time.</li> <li>The contents of the screen if running on Windows.</li> <li>The egd socket specified with the <i>EGD</i> flag.</li> <li>The egd socket specified with `--with-egd-sock' at compile time.</li> <li>The /dev/urandom device.</li>
</ul>
<p>Note that on Windows machines that do not have console user interaction (mouse movements, creating windows, etc.) the screen contents are not variable enough to be sufficient, and you should provide a random file for use with the <i>RNDfile</i> flag.</p>
<p>Note that the file specified with the <i>RNDfile</i> flag should contain random data -- that means it should contain different information each time <b>stunnel</b> is run. This is handled automatically unless the <i>RNDoverwrite</i> flag is used. If you wish to update this file manually, the <i>openssl rand</i> command in recent versions of <b>OpenSSL</b>, would be useful.</p>
<p>Important note: If /dev/urandom is available, <b>OpenSSL</b> often seeds the PRNG with it while checking the random state. On systems with /dev/urandom <b>OpenSSL</b> is likely to use it even though it is listed at the very bottom of the list above. This is the behaviour of <b>OpenSSL</b> and not <b>stunnel</b>.</p> <h3>DH PARAMETERS</h3>
<p><b>stunnel</b> 4.40 and later contains hardcoded 2048-bit DH parameters. Starting with <b>stunnel</b> 5.18, these hardcoded DH parameters are replaced every 24 hours with autogenerated temporary DH parameters. DH parameter generation may take several minutes.</p>
<p>Alternatively, it is possible to specify static DH parameters in the certificate file, which disables generating temporary DH parameters:</p>
<dl> 
 
<dd> <pre>openssl dhparam 2048 &gt;&gt; stunnel.pem
    </pre> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>•</dt> 
<dd><i>@sysconfdir@/stunnel/stunnel.conf</i></dd>
</dl> <p><b>stunnel</b> configuration file</p> <h2>BUGS</h2>
<p>The <i>execArgs</i> option and the Win32 command line do not support quoting.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="https://www.stunnel.org/">https://www.stunnel.org/</a></dd>
</dl> <p><b>stunnel</b> Application</p> <dl> 
<dt>•</dt> 
<dd><a href="https://openssl-library.org/">https://openssl-library.org/</a></dd>
</dl> <p><b>OpenSSL</b> Library</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Michał Trojnara</dd>
</dl> <p><a href="mailto:Michal.Trojnara@stunnel.org">Michal.Trojnara@stunnel.org</a></p>
