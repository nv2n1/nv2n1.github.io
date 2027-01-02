---
title: "openvpn2(1)"
name: "openvpn2"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn2/"
description: "openvpn2 – OpenVPN 2 wrapper to OpenVPN 3 Linux"
---

<p>openvpn2 - OpenVPN 2 wrapper to OpenVPN 3 Linux</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn2 [ OPTIONS ]
openvpn2 -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openvpn2</b> command line wrapper to OpenVPN 3 Linux attempts to provide a similar command line interface as the classic <b>OpenVPN 2.x</b> releases. Since <b>OpenVPN 3</b> does not support all the options available in <b>OpenVPN 2.x</b>, some options is not available or will be ignored.</p>
<p>In addition the OpenVPN 3 Linux project provides only a client at the moment, so all server side related options are not available.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--auth</b><i> ALG</i></dt> 
<dd>Authenticate packets with HMAC using message digest algorithm alg (default=SHA1)</dd> 
<dt><b>--auth-retry</b><i> MODE</i></dt> 
<dd>Defines how authentication failures should be handled. Valid modes are:</dd>
</dl> <dl> 
<dt><b><b>none</b></b></dt> 
<dd>Disconnect on authentication failures (default)</dd> 
<dt><b><b>nointeract</b></b></dt> 
<dd>Reuse already collected credentials</dd> 
<dt><b><b>interact</b></b></dt> 
<dd>Ask for new credentials from the user</dd>
</dl>
<p>Currently, the OpenVPN 3 Linux client implementation ignores this option.</p>
<dl> 
<dt><b>--auth-user-pass</b></dt> 
<dd>Authenticate with server using username/password</dd> 
<dt><b>--ca</b><i> FILE</i></dt> 
<dd>Certificate authority file in .pem format containing root certificate</dd> 
<dt><b>--cd</b><i> DIR</i></dt> 
<dd>Change working directory to the given directory</dd> 
<dt><b>--cert</b><i> FILE</i></dt> 
<dd>Certificate authority file in .pem format by a Certificate Authority in <b>--ca</b> file</dd> 
<dt><b>--cipher</b><i> ALG</i></dt> 
<dd>Encrypt packets with cipher algorithm alg (default=BF- CBC)</dd> 
<dt><b>--client</b></dt> 
<dd>Configures client configuration mode (mandatory)</dd> 
<dt><b>--comp-lzo</b><i> &lt;MODE&gt;</i></dt> 
<dd>Use LZO compression</dd> 
<dt><b>--compress</b><i> &lt;ALG&gt;</i></dt> 
<dd>Compress using algorithm ALG</dd> 
<dt><b>--config</b><i> FILE</i></dt> 
<dd>Read configuration options from file</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run the VPN tunnel in the background</dd> 
<dt><b>--dev</b><i> DEV-NAME</i></dt> 
<dd>Virtual interface name to use for VPN tunnel. Defaults to <b>tun</b>. Usually ignored, as the interface name is created on-the-fly in OpenVPN 3.</dd> 
<dt><b>--dev-type</b><i> DEV-TYPE</i></dt> 
<dd>Defines the virtual interface type. Only <b>tun</b> is supported, which is the default.</dd> 
<dt><b>--dhcp-option</b><i> OPTION</i></dt> 
<dd>Set DHCP options which can be picked up by the OS configuring DNS, etc.</dd>
</dl><dl> 
<dt><b>--enable-dco | --disable-dco</b></dt> 
<dd>Enable or disabled the Data Channel Offload (DCO) kernel acceleration module support. The default is disabled, but this option is present for compatibility with OpenVPN 2.6. The <b>--enable-dco</b> option is OpenVPN 3 Linux specific.</dd>
</dl><dl> 
<dt><b>--extra-certs</b><i> FILE</i></dt> 
<dd>Specify a file containing one or more PEM certs (concatenated together) that complete the local certificate chain.</dd> 
<dt><b>--float</b></dt> 
<dd>Allow remote to change its IP address/port.</dd> 
<dt><b>--hand-window</b><i> SEC</i></dt> 
<dd>Handshake window. The TLS-based key exchange must finalize within SEC seconds handshake initiation by any peer. (Default 60 seconds)</dd> 
<dt><b>--http-proxy</b><i> ARGS</i></dt> 
<dd>Connect to a remote host via a specified HTTP proxy. This option takes 2 mandatory options, SERVER and PORT, which defines the HTTP proxy and port to use. <p>Optional arguments are AUTH-FLAG which can be <i>auto-nct</i> which enables clear-text passwords to be used.</p> <p>OpenVPN 2.x also adds an optional AUTH-METHOD flag as the last argument, this is auto-detected in OpenVPN 3.</p> </dd> 
<dt><b>--http-proxy-user-pass</b><i> FILE</i></dt> 
<dd>Fetch HTTP proxy credentials from FILE</dd> 
<dt><b>--ifconfig</b><i> ARGS</i></dt> 
<dd>Configures the TUN/TAP device for IPv4. This option takes two mandatory arguments, the IPv4 address to use and the netmask for the network.</dd> 
<dt><b>--ifconfig-ipv6</b><i> ARGS</i></dt> 
<dd>Configures the TUN/TAP device for IPv6. This option takes one mandatory argument, the IPv6 address including its PREFIX. An optional REMOTE_ENDPOINT can be given at the end.</dd> 
<dt><b>--ignore-unknown-options</b><i> OPTION</i></dt> 
<dd>If the listed OPTION(s) are not understood, the option parser in the OpenVPN 3 Core library will ignore these options instead of complaining about unknown or unused options.</dd> 
<dt><b>--inactive</b><i> ARGS</i></dt> 
<dd>This option takes one mandatory argument, SECONDS, which defines how many seconds the tunnel can idle before disconnecting. An optional BYTES argument can be added which also takes the number of bytes passed over the tunnel within SECONDS of inactivity. The traffic must be higher than this minimum BYTES to keep the tunnel alive.</dd> 
<dt><b>--keepalive</b><i> ARGS</i></dt> 
<dd>Instructs the client to ping the server over the OpenVPN Control Channel every PING_SECONDS. An optional argument defines, RECONNECT_SECONDS how long it should go before the client should attempt to reconnect if there is no response from the server.</dd> 
<dt><b>--key</b><i> FILE</i></dt> 
<dd>Local private key in .pem format</dd> 
<dt><b>--key-direction</b><i> DIR</i></dt> 
<dd>Set key direction for static keys. Valid values: <b>0</b>, <b>1</b></dd> 
<dt><b>--local</b><i> HOST</i></dt> 
<dd>Local host name or IP address to to bind against on local side</dd> 
<dt><b>--lport</b><i> PORT</i></dt> 
<dd>TCP/UDP port number for local bind (default <b>1194</b>)</dd> 
<dt><b>--mode</b><i> MODE</i></dt> 
<dd>Operational mode. Only <b>client</b> is accepted.</dd> 
<dt><b>--mssfix</b><i> BYTES</i></dt> 
<dd>Set upper bound on TCP MSS (Default tun-mtu size)</dd> 
<dt><b>--ns-cert-type</b><i> TYPE</i></dt> 
<dd>(DEPRECATED) Require that peer certificate is signed with an explicit nsCertType designation. Migrate to <b>--remote-cert-tls</b> as soon as possible. Valid values: <b>client</b>, <b>server</b></dd> 
<dt><b>--persist-tun</b></dt> 
<dd>Keep tun/tap device open across connection restarts</dd> 
<dt><b>--ping</b><i> SECS</i></dt> 
<dd>Ping remote once per SECS seconds</dd> 
<dt><b>--ping-restart</b><i> SECS</i></dt> 
<dd>Restart if n seconds pass without reception of remote ping</dd> 
<dt><b>--pkcs12</b><i> FILE</i></dt> 
<dd>PKCS#12 file containing local private key, local certificate and optionally the root CA certificate</dd> 
<dt><b>--port</b><i> PORT</i></dt> 
<dd>TCP/UDP port number for both local and remote.</dd> 
<dt><b>--profile-override</b><i> OVERRIDE</i></dt> 
<dd>OpenVPN 3 specific feature, allowing to set some local overrides or disable some functionality. This option takes two arguments, an <i>OVERRIDE-KEY</i> and an <i>OVERRIDE-VALUE</i>. Valid keys and values are:</dd>
</dl> <dl> 
<dt><b><b>server-override</b></b></dt> 
<dd>A server host name</dd> 
<dt><b><b>port-override</b></b></dt> 
<dd>A port number</dd> 
<dt><b><b>proto-override</b></b></dt> 
<dd>Override connection protocol. Valid values: <b>tcp</b> or <b>udp</b></dd> 
<dt><b><b>persist-tun</b></b></dt> 
<dd>Alternative approach to set <i>--persist-tun</i>.</dd> 
<dt><b><b>ipv6</b></b></dt> 
<dd>Enable or disable IPv6 inside the tunnel. Valid values: <b>yes</b>, <b>no</b> or <b>default</b></dd> 
<dt><b><b>enable-legacy-algorithms</b></b></dt> 
<dd>Enables non-AEAD ciphers supported by the TLS library. See <b>openvpn3-config-manage</b>(1) for details.</dd> 
<dt><b><b>allow-compression</b></b></dt> 
<dd>Allows the connection to use compression. See <b>openvpn3-config-manage</b>(1) for details. Valid values: <b>yes</b>, <b>no</b> or <b>asym</b></dd> 
<dt><b><b>dns-fallback-google</b></b></dt> 
<dd>If set to true, the DNS resolver settings will include Google DNS servers.</dd> 
<dt><b><b>dns-setup-disabled</b></b></dt> 
<dd>Disable configuring pushed DNS settings. Valid values: <b>true</b> or <b>false</b></dd> 
<dt><b><b>dns-sync-lookup</b></b></dt> 
<dd>Do synchronous DNS lookup instead of the default, asynchronous. Valid values: <b>true</b> or <b>false</b></dd> 
<dt><b><b>auth-fail-retry</b></b></dt> 
<dd>Try to reconnect even if the server rejected the connection due to authentication failure. Valid values: <b>true</b> or <b>false</b></dd> 
<dt><b><b>proxy-host</b></b></dt> 
<dd>Proxy server host name for the VPN tunnel</dd> 
<dt><b><b>proxy-port</b></b></dt> 
<dd>Proxy server port number</dd> 
<dt><b><b>proxy-username</b></b></dt> 
<dd>Username used for proxy authentication</dd> 
<dt><b><b>proxy-password</b></b></dt> 
<dd>Password used for proxy authentication</dd> 
<dt><b><b>proxy-auth-cleartext</b></b></dt> 
<dd>Valid values: <b>true</b> or <b>false</b></dd>
</dl>
<p>These overrides are described further in <b>openvpn3-config-manage</b>(1)</p>
<dl> 
<dt><b>--proto</b><i> PROTO</i></dt> 
<dd>Use protocol PROTO for communicating with peer. Valid values: <b>udp</b>, <b>tcp</b></dd> 
<dt><b>--push-peer-info</b></dt> 
<dd>Push client info to server</dd> 
<dt><b>--redirect-gateway</b><i> FLAGS</i></dt> 
<dd>Automatically execute routing commands to redirect all outgoing IP traffic through the VPN. Valid flags: <b>autolocal</b>, <b>def1</b>, <b>bypass-dhcp</b>, <b>bypass-dns</b>, <b>block-local</b>, <b>ipv4</b>, <b>!ipv4</b>, <b>ipv6</b>, <b>!ipv6</b></dd> 
<dt><b>--redirect-private</b><i> FLAGS</i></dt> 
<dd>Like <b>--redirect-gateway</b>, but omit actually changing default gateway. Valid flags: <b>autolocal</b>, <b>def1</b>, <b>bypass-dhcp</b>, <b>bypass-dns</b>, <b>block-local</b>, <b>ipv4</b>, <b>!ipv4</b>, <b>ipv6</b>, <b>!ipv6</b></dd> 
<dt><b>--remote</b><i> ARGS</i></dt> 
<dd>Defines the remote server to connect to. One mandatory argument must be given, containing either an <i>IP address</i> or an <i>hostname</i> to the server. An optional <i>PORT</i> number can be given (default: <b>1194</b>) and at the end the <i>PROTOCOL</i> can be specified (default: <b>udp</b>). This option can be given multiple times and the client will try all remote entries until it is able to establish a connection. The order of arguments are: <i>HOST/IP</i>, <i>PORT</i> and <i>PROTOCOL</i></dd> 
<dt><b>--remote-cert-eku</b><i> OID</i></dt> 
<dd>Require the peer certificate to be signed with explicit extended key usage. <i>OID</i> can be an object identifier or OpenSSL string representation.</dd> 
<dt><b>--remote-cert-ku</b><i> ID</i></dt> 
<dd>Require that the peer certificate was signed with explicit key usage (<i>ID</i>). More than one ID can be provided. Must be hexadecimal notation of integers</dd> 
<dt><b>--remote-cert-tls</b><i> TYPE</i></dt> 
<dd>Require that peer certificate is signed with explicit key usage and extended key usage based RFC3280 rules. Valid values: <b>client</b>, <b>server</b></dd> 
<dt><b>--remote-random</b></dt> 
<dd>If multiple <b>--remote</b> options specified, choose one randomly</dd> 
<dt><b>--reneg-sec</b><i> SECS</i></dt> 
<dd>Renegotiate data channel key after SECS seconds. (Default: <b>3600</b>)</dd> 
<dt><b>--route</b><i> ARGS</i></dt> 
<dd>Add route to routing table after connection is established. Multiple routes can be specified. <p>This option takes one mandatory argument, IP-ADDRESS to route over the VPN. The two optional arguments are NETMASK (default: <b>255.255.255.255</b>) and the gateway to use (defaults to use configured <b>--route-gateway</b> or the VPN server IP address).</p> </dd> 
<dt><b>--route-gateway</b><i> &lt;GW|dhcp&gt;</i></dt> 
<dd>Specify a default gateway for use with <b>--route</b>. See <b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8) man page for dhcp mode</dd> 
<dt><b>--route-ipv6</b><i> ARGS</i></dt> 
<dd>Add IPv6 route to routing table after connection is established. Multiple routes can be specified. <p>This option takes one mandatory argument IP-RANGE/PREFIX. An optional <i>GATEWAY</i> can be set, which overrides the default server VPN IPv6 address and the second argument which sets the route <i>METRIC</i> value.</p> </dd> 
<dt><b>--route-metric</b><i> METRIC</i></dt> 
<dd>Specify a default metric for use with <b>--route</b></dd> 
<dt><b>--route-nopull</b></dt> 
<dd>Do not configure routes pushed by remote server</dd> 
<dt><b>--server-poll-timeout</b><i> SECS</i></dt> 
<dd>How long to wait for a response from a remote server during connection setup (Default: <i>120</i> seconds)</dd> 
<dt><b>--setenv</b><i> ARGS</i></dt> 
<dd>Set a custom environmental variable to pass to script. This takes two mandatory arguments, variable NAME and VALUE.</dd> 
<dt><b>--static-challenge</b><i> ARGS</i></dt> 
<dd>Enable static challenge/response protocol. This takes one mandatory option, <i>MESSAGE</i>, which will be presented to the user before the connection attempt. An optional argument, <i>ECHO</i>, indicates if the user input should be echoed back to the user during input entry.</dd> 
<dt><b>--tcp-queue-limit</b><i> NUM</i></dt> 
<dd>Maximum number (<i>NUM</i>)of queued TCP output packets</dd> 
<dt><b>--tls-auth</b><i> ARGS</i></dt> 
<dd>Enables an additional HMAC authentication on TLS control channel. This takes a mandatory argument, <i>FILE</i>, which must be a shared secret between server and client. The optional <i>KEY-DIRECTION</i> argument defines which sub-key pair in <i>FILE</i> to use for HMAC signing and verification. Valid values are <b>0</b> or <b>1</b>.</dd> 
<dt><b>--tls-cert-profile</b><i> PROFILE</i></dt> 
<dd>Sets certificate profile which defines acceptable crypto algorithms. Valid profiles: legacy, preferred, suiteb</dd> 
<dt><b>--tls-client</b></dt> 
<dd>Enable TLS and assume client role during TLS handshake. Implicitly added when using <b>--client</b></dd> 
<dt><b>--tls-crypt</b><i> FILE</i></dt> 
<dd>Encrypts the TLS control channel with a shared secret key (FILE). This CANNOT be combined with <b>--tls-auth</b></dd> 
<dt><b>--tls-timeout</b><i> SECS</i></dt> 
<dd>Packet retransmit timeout on TLS control channel if no ACK from remote within n seconds. (Default: <i>2</i> seconds)</dd> 
<dt><b>--topology</b><i> TYPE</i></dt> 
<dd>Set tunnel topology type. Default is <b>net30</b>. Recommended: <b>subnet</b>, but this must match the server setting. Valid topologies: <b>subnet</b>, <b>net30</b></dd> 
<dt><b>--tran-window</b><i> SECS</i></dt> 
<dd>Transition window -- old data channel key can live this many seconds after new after new key renegotiation begins. (Default: <b>3600</b> secs)</dd> 
<dt><b>--tun-mtu</b><i> SIZE</i></dt> 
<dd>Set TUN/TAP device MTU to SIZE and derive TCP/UDP from it (default is 1500)</dd> 
<dt><b>--verb</b><i> LEVEL</i></dt> 
<dd>Set log verbosity level. Log levels are NOT compatible with OpenVPN 2 <b>--verb</b></dd> 
<dt><b>--verify-x509-name</b><i> ARGS</i></dt> 
<dd>Accept connections only with a host with a specific X509 subject or CN match string. This option takes one mandatory argument, which is a MATCH string and an optional match FLAG. <p>FLAG can be:</p> </dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Match against complete X.509 Common Name field</dd> 
<dt><b><b>name-prefix</b></b></dt> 
<dd>The MATCH value must be match the beginning of the X.509 Common Name field. If the X.509 certificate contains <b>server-1.example.org</b>, it will be a match if the MATCH value is <b>server-</b>. It will not be a match if values like <b>server-2</b> or <b>.example.org</b> is used.</dd> 
<dt><b><b>subject</b></b></dt> 
<dd>The MATCH value must be the full and complete X.509 Subject field. This is the default behaviour.</dd>
</dl>
<h2>IGNORED OPTIONS</h2>
<p>The options in this list will be silently ignored. Some of these options have not yet been implemented in the OpenVPN 3 Core library and others are not relevant any more. But none of these options will break any existing configurations.</p> <dl> 
<dt><b>--auth-nocache</b></dt> 
<dd>Do not cache --askpass or --auth-user-pass in virtual memory. Not applicable with OpenVPN 3 due to different credentials storage model.</dd> 
<dt><b>--chroot</b><i> DIR</i></dt> 
<dd>Chroot to this directory after initialization. Not applicable with OpenVPN 3, which uses a different execution model.</dd> 
<dt><b>--data-ciphers</b><i> CIPHERLIST</i></dt> 
<dd>OpenVPN 2.5 introduced this option has a replacement to <b>--ncp-ciphers</b>. This is primarily intended to be used when migrating away from the prior default BF-CBC cipher. With Negotiable Cipher Parameters (NCP), this should not be needed in the future. OpenVPN 3 also has a different way of handling this situation and is believed to not have the same connectivity issues as OpenVPN 2.4 and newer 2.x releases could have against older OpenVPN 2.x servers.</dd> 
<dt><b>--data-ciphers-fallback</b><i> ALG</i></dt> 
<dd>This is tightly coupled to <b>--data-ciphers</b> and is also not used nor supported by OpenVPN 3.</dd> 
<dt><b>--dev-node</b><i> NODE</i></dt> 
<dd>OpenVPN 2.x will use /dev/net/tun, /dev/tun, /dev/tap, etc by default when creating the tun/tap interface. This is handled differently in OpenVPN 3 Linux and is not configurable by front-ends like <b>openvpn2</b> or <b>openvpn3</b>, since the virtual network interface creation is handled by the <b>openvpn3-service-netcfg</b>(8) service.</dd> 
<dt><b>--down</b></dt> 
<dd>Run a script after the tunnel has been torn down. Running scripts via OpenVPN 3 is not supported, and using this option will display a warning. See the NOTES section below for details.</dd> 
<dt><b>--down-pre</b></dt> 
<dd>This is related to when the <b>--down</b> script is being run during the disconnection. See the NOTES section below regarding script execution in OpenVPN 3.</dd> 
<dt><b>--explicit-exit-notify</b><i> &lt;ATTEMPTS&gt;</i></dt> 
<dd>On exit/restart, send exit signal to remote end. Automatically configured with OpenVPN 3</dd> 
<dt><b>--group</b><i> GROUP</i></dt> 
<dd>Run OpenVPN with GROUP group credentials. Not needed with OpenVPN 3 which uses a different privilege separation approach</dd> 
<dt><b>--mute-replay-warnings</b></dt> 
<dd>OpenVPN 2.5 and older can hide warnings related to replayed packets. Packet replays are not reported in the same way in OpenVPN 3 Core library, so this option makes no behavioural change.</dd> 
<dt><b>--ncp-ciphers</b><i> CIPHERLIST</i></dt> 
<dd>OpenVPN 2.4 option renamed to <b>--data-ciphers</b> in OpenVPN 2.5. Ignored in OpenVPN 3.</dd> 
<dt><b>--nice</b><i> LEVEL</i></dt> 
<dd>Change process priority. Not supported in OpenVPN 3</dd> 
<dt><b>--nobind</b></dt> 
<dd>Do not bind to local address and port. This is default behaviour in OpenVPN 3</dd> 
<dt><b>--persist-key</b></dt> 
<dd>Do not re-read key files across connection restarts. Not needed. OpenVPN 3 keeps keys as embedded file elements in the configuration</dd> 
<dt><b>--rcvbuf</b><i> SIZE</i></dt> 
<dd>Set the TCP/UDP receive buffer size. Not supported in OpenVPN 3</dd> 
<dt><b>--resolv-retry</b><i> SECS</i></dt> 
<dd>If hostname resolve fails for <b>--remote</b>, retry resolve for n seconds before failing. Not supported by OpenVPN 3.</dd> 
<dt><b>--script-security</b><i> LEVEL</i></dt> 
<dd>This option is ignored, as OpenVPN 3 itself does not execute any external scripts.</dd> 
<dt><b>--sndbuf</b><i> SIZE</i></dt> 
<dd>Set the TCP/UDP send buffer size. Not supported in OpenVPN 3.</dd> 
<dt><b>--socket-flags</b><i> FLAGS</i></dt> 
<dd>Applies flags to the transport socket. Not supported in OpenVPN 3.</dd> 
<dt><b>--up</b></dt> 
<dd>Run a script after the tunnel has been established. Running scripts via OpenVPN 3 is not supported, and using this option will display a warning. See the NOTES section below for details.</dd> 
<dt><b>--user</b><i> USER</i></dt> 
<dd>Run OpenVPN with USER user credentials. Not needed with OpenVPN 3 which uses a different privilege separation approach</dd>
</dl><h2>NOTES</h2> <h3>SCRIPT EXECUTION</h3>
<p>OpenVPN 3 does not implement any support for running external scripts or program during its life cycle. This is by design. Running scripts is a security risk, and needs to be handled carefully. In classic OpenVPN 2.x setups, scripts are run with the same privileges as the <b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8) process. If the process is started as root, the script may be run as root. Which is why the <b>--script-security</b> option is available and by default disabling running most external programs.</p>
<p>This does not mean it is impossible to trigger programs to perform operations when certain OpenVPN events occur. OpenVPN 3 Linux is using D-Bus actively and it issues several signals as the state changes. It also means you can write your own front-end doing its own calls how you prefer while starting and managing the VPN session at the same time. This allows a much better flexibility and allows one to adopt VPN session management into the execution flow which is needed. And the implementation can do its own security assessments on how it will tackle these scenarios.</p>
<p>There are at least three ways how to adopt to the OpenVPN 3 model:</p> <h3>1. Watching D-Bus StateChange signals for your own sessions</h3>
<p>When a session is started, it is possible to subscribe to signals issued by the VPN client process over D-Bus. It is only possible to subscribe to signals related to the session owner's own sessions. These signals are sent by the Session Manager (<b>net.openvpn.v3.sessions</b>, <b>openvpn3-service-sessionmgr</b>(8))</p>
<p>Example:</p> 
<pre>$ dbus-monitor --system --monitor sender=net.openvpn.v3.sessions,interface=net.openvpn.v3.sessions,member=StatusChange
</pre>
<h3>2. Manage the life cycle of VPN sessions on your own</h3>
<p>This means wrapping the starting of VPN sessions on your own. Either you wrap <b>openvpn3 session-start</b> or <b>openvpn2</b> calls in your own scripts, or you can connect directly to the Configuration Manager (<b>net.openvpn.v3.configuration</b>, <b>openvpn3-service-configmgr</b>(8)) and Session Manager (<b>net.openvpn.v3.sessions</b>, <b>openvpn3-service-sessionmgr</b>(8)) to import configuration profiles and start/stop VPN sessions as needed, as well as subscribing to D-Bus signals as well to handle various the states a VPN session will go through. This is fairly simple to do using the already available openvpn3 Python module. Example code can be found in the OpenVPN 3 Linux source tree &lt;https://github.com/OpenVPN/openvpn3-linux/tree/master/src/tests/python&gt; [1] or by studying the source code of <b>openvpn2</b>(1) and <b>openvpn3-systemd</b>(8), which both are Python scripts.</p>
<p>Configurations and sessions managed via D-Bus by your own scripts can still be further managed by the <b>openvpn3</b>(1) command line interface.</p> <h3>3. Subscribing to NetworkChange signals from net.openvpn.v3.netcfg &lt;https://github.com/OpenVPN/openvpn3-linux/blob/master/docs/dbus/dbus-service-net.openvpn.v3.netcfg.md&gt; [2]</h3>
<p>This is also a scripting possibility, which is more useful for system wide script triggering. A program or script can subscribe to specific network change events caused by OpenVPN sessions. These signals contains information about virtual network interfaces which has been created or removed, IP addresses added or removed from devices, routing configuration as well as DNS resolver changes.</p>
<p>For an example how to do this, see the example script &lt;https://github.com/OpenVPN/openvpn3-linux/blob/master/src/tests/python/netcfg-netchg-subscription&gt; [3] in the OpenVPN 3 Linux source directory.</p>
<p><b>Please note</b> that, by default, this script must be run as <b>root</b> or the <b>openvpn</b> user on the system. It is possible to allow other users or groups this privilege, by extending the D-Bus policy for the <b>net.openvpn.v3.netcfg</b> service. But granting this privilege too widely may result in unwanted information leakage related to VPN interface configurations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8) <b>openvpn3</b>(1) <b>openvpn3-config-manage</b>(1)</p>
<dl> 
<dt>[1]</dt> 
<dd>&lt;https://github.com/OpenVPN/openvpn3-linux/tree/master/src/tests/python&gt;</dd> 
<dt>[2]</dt> 
<dd>&lt;https://github.com/OpenVPN/openvpn3-linux/blob/master/docs/dbus/dbus-service-net.openvpn.v3.netcfg.md&gt;</dd> 
<dt>[3]</dt> 
<dd>&lt;https://github.com/OpenVPN/openvpn3-linux/blob/master/src/tests/python/netcfg-netchg-subscription&gt;</dd>
</dl>
