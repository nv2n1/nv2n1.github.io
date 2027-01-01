---
title: "sslsplit.conf(5)"
name: "sslsplit-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sslsplit-conf/"
description: "sslsplit.conf – Configuration file for SSLsplit"
---

<p><b>sslsplit.conf</b> - Configuration file for SSLsplit</p> <h2>DESCRIPTION</h2>
<p>The file sslsplit.conf configures SSLsplit, <a href="/docs/linux/man/1-sslsplit/">sslsplit</a>(1).</p> <h2>FILE FORMAT</h2>
<p>The file consists of comments and options with arguments. Each line which starts with a hash (<b>#</b>) symbol is ignored by the parser. Options and arguments are of the form <b>Option Argument</b>. The arguments are of the following types:</p>
<dl> 
<dt><b>BOOL</b></dt> 
<dd>Boolean value (yes/no).</dd> 
<dt><b>STRING</b></dt> 
<dd>String.</dd>
</dl> <h2>DIRECTIVES</h2>
<p>When an option is not used (hashed or doesn't exist in the configuration file) sslsplit takes a default action. If an option does not have a command line equivalent, -o opt=val option can be used to override it on the command line.</p>
<dl> 
<dt><b>CACert STRING</b></dt> 
<dd>Use CA cert (and key) to sign forged certs. Equivalent to -c command line option.</dd> 
<dt><b>CAKey STRING</b></dt> 
<dd>Use CA key (and cert) to sign forged certs. Equivalent to -k command line option.</dd> 
<dt><b>ClientCert STRING</b></dt> 
<dd>Use cert from pemfile when destination requests client certs. Equivalent to -a command line option.</dd> 
<dt><b>ClientKey STRING</b></dt> 
<dd>Use key from pemfile when destination requests client certs. Equivalent to -b command line option.</dd> 
<dt><b>CAChain STRING</b></dt> 
<dd>Use CA chain from pemfile (intermediate and root CA certs). Equivalent to -C command line option.</dd> 
<dt><b>LeafKey STRING</b></dt> 
<dd>Use key from pemfile for generating leaf certs. Equivalent to -K command line option. <br/> Default: generate</dd> 
<dt><b>LeafCRLURL STRING</b></dt> 
<dd>Use URL as CRL distribution point for all forged leaf certs. Equivalent to -q command line option.</dd> 
<dt><b>LeafCertDir STRING</b></dt> 
<dd>Use cert+chain+key PEM files from certdir to target all sites matching the common names (non-matching: generate if CA). Equivalent to -t command line option.</dd> 
<dt><b>DefaultLeafCert STRING</b></dt> 
<dd>Use cert+chain+key from PEM file for leaf certificates if there is no match in <b>LeafCertDir</b>. Equivalent to -A command line option.</dd> 
<dt><b>WriteGenCertsDir STRING</b></dt> 
<dd>Write leaf key and only generated certificates to gendir. Equivalent to -w command line option.</dd> 
<dt><b>WriteAllCertsDir STRING</b></dt> 
<dd>Write leaf key and all certificates to gendir. Equivalent to -W command line option.</dd> 
<dt><b>DenyOCSP BOOL</b></dt> 
<dd>Deny all OCSP requests on all proxyspecs. Equivalent to -O command line option.</dd> 
<dt><b>Passthrough BOOL</b></dt> 
<dd>Passthrough SSL connections if they cannot be split because of client cert auth or no matching cert and no CA. Equivalent to -P command line option. <br/> Default: drop</dd> 
<dt><b>DHGroupParams STRING</b></dt> 
<dd>Use DH group params from pemfile. Equivalent to -g command line option. <br/> Default: keyfiles or auto</dd> 
<dt><b>ECDHCurve STRING</b></dt> 
<dd>Use ECDH named curve. Equivalent to -G command line option. <br/> Default: prime256v1</dd> 
<dt><b>SSLCompression BOOL</b></dt> 
<dd>Enable/disable SSL/TLS compression on all connections. Equivalent to -Z command line option.</dd> 
<dt><b>ForceSSLProto STRING</b></dt> 
<dd>Force SSL/TLS protocol version only. Equivalent to -r command line option. <br/> Default: all</dd> 
<dt><b>DisableSSLProto STRING</b></dt> 
<dd>Disable SSL/TLS protocol version. Equivalent to -R command line option. <br/> Default: none</dd> 
<dt><b>Ciphers STRING</b></dt> 
<dd>Use the given OpenSSL cipher suite spec. Equivalent to -s command line option. <br/> Default: ALL:-aNULL</dd> 
<dt><b>OpenSSLEngine STRING</b></dt> 
<dd>The OpenSSL engine to activate, either the ID or the full path to the shared library implementing the engine. If an ID is given, the engine needs to be known to the system-wide OpenSSL configuration. Only available if built against a version of OpenSSL with engine support. Equivalent to -x command line option.</dd> 
<dt><b>NATEngine STRING</b></dt> 
<dd>Specify default NAT engine to use. Equivalent to -e command line option.</dd> 
<dt><b>User STRING</b></dt> 
<dd>Drop privileges to user. Equivalent to -u command line option. <br/> Default: nobody, if run as root</dd> 
<dt><b>Group STRING</b></dt> 
<dd>Drop privileges to group. Equivalent to -m command line option. <br/> Default: Primary group of user</dd> 
<dt><b>Chroot STRING</b></dt> 
<dd>chroot() to jaildir (impacts sni proxyspecs, see <a href="/docs/linux/man/1-sslsplit/">sslsplit</a>(1)). Equivalent to -j command line option.</dd> 
<dt><b>PidFile STRING</b></dt> 
<dd>Write pid to file. Equivalent to -p command line option.</dd> 
<dt><b>ConnectLog STRING</b></dt> 
<dd>Connect log: log one line summary per connection to logfile. Equivalent to -l command line option.</dd> 
<dt><b>ContentLog STRING</b></dt> 
<dd>Content log: full data to file or named pipe (excludes ContentLogDir/ContentLogPathSpec). Equivalent to -L command line option.</dd> 
<dt><b>ContentLogDir STRING</b></dt> 
<dd>Content log: full data to separate files in dir (excludes ContentLog/ContentLogPathSpec). Equivalent to -S command line option.</dd> 
<dt><b>ContentLogPathSpec STRING</b></dt> 
<dd>Content log: full data to sep files with % subst (excludes ContentLog/ContentLogDir). Equivalent to -F command line option.</dd> 
<dt><b>LogProcInfo BOOL</b></dt> 
<dd>Look up local process owning each connection for logging. Equivalent to -i command line option.</dd> 
<dt><b>PcapLog STRING</b></dt> 
<dd>Pcap log: packets to pcapfile (excludes PcapLogDir/PcapLogPathSpec). Equivalent to -X command line option.</dd> 
<dt><b>PcapLogDir STRING</b></dt> 
<dd>Pcap log: packets to separate files in dir (excludes PcapLog/PcapLogPathSpec). Equivalent to -Y command line option.</dd> 
<dt><b>PcapLogPathSpec STRING</b></dt> 
<dd>Pcap log: packets to sep files with % subst (excludes PcapLog/PcapLogDir). Equivalent to -y command line option.</dd> 
<dt><b>MirrorIf STRING</b></dt> 
<dd>Mirror packets to interface. Equivalent to -I command line option.</dd> 
<dt><b>MirrorTarget STRING</b></dt> 
<dd>Mirror packets to target address (used with MirrorIf). Equivalent to -T command line option.</dd> 
<dt><b>MasterKeyLog STRING</b></dt> 
<dd>Log master keys to logfile in SSLKEYLOGFILE format. Equivalent to -M command line option.</dd> 
<dt><b>Daemon BOOL</b></dt> 
<dd>Daemon mode: run in background, log error messages to syslog. Equivalent to -d command line option.</dd> 
<dt><b>Debug BOOL</b></dt> 
<dd>Debug mode: run in foreground, log debug messages on stderr. Equivalent to -D command line option.</dd> 
<dt><b>VerifyPeer BOOL</b></dt> 
<dd>Verify peer using default certificates. <br/> Default: no</dd> 
<dt><b>AddSNIToCertificate BOOL</b></dt> 
<dd>When disabled, never add the SNI to forged certificates, even if the SNI provided by the client does not match the server certificate's CN/SAN. Helps pass the wrong.host test at https://badssl.com. <br/> Default: yes</dd> 
<dt><b>ProxySpec STRING</b></dt> 
<dd>Proxy specification: type listenaddr+port [natengine|targetaddr+port|&quot;sni&quot;+port]. Multiple specs are allowed, one on each line.</dd>
</dl> <h2>FILES</h2>
<p>/etc/sslsplit/sslsplit.conf</p> <h2>AUTHOR</h2>
<p>The config file facility was added by Soner Tari &lt;sonertari@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sslsplit/">sslsplit</a>(1)</p>
