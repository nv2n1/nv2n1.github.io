---
title: "openvpn3-config-manage(1)"
name: "openvpn3-config-manage"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-config-manage/"
description: "openvpn3-config-manage – OpenVPN 3 Linux - Configuration Profile Management"
---

<p>openvpn3-config-manage - OpenVPN 3 Linux - Configuration Profile Management</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 config-manage -o DBUS-PATH | --path DBUS-PATH | --config CONFIG-NAME [OPTIONS]
openvpn3 config-manage -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Manage settings for an imported configuration profile. This allows one to override parts of the original config profile. Note that this will not be reflected in the output of <b>openvpn3 config-dump</b>. Use <b>openvpn3 config-manage --show</b> to see the existing overrides.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-o</b><i> DBUS-PATH,<b></b></i><b><b> --path</b></b><i><b> DBUS-PATH</b></i></dt> 
<dd>D-Bus configuration path to the configuration to delete. This can be found in <b>openvpn3 configs-list</b>.</dd> 
<dt><b>--config-path</b><i> DBUS-PATH</i></dt> 
<dd>Alias for <b>--path</b>.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the configuration profile name is given instead. Available configuration names can be found via <b>openvpn3 configs-list</b>.</dd> 
<dt><b>-r</b><i> NEW-CONFIG-NAME,<b></b></i><b><b> --rename</b></b><i><b> NEW-CONFIG-NAME</b></i></dt> 
<dd>Renames the configuration profile</dd> 
<dt><b>--tag</b><i> TAG-VALUE</i></dt> 
<dd>Adds a tag value to a configuration profile</dd> 
<dt><b>--remove-tag</b><i> TAG-VALUE</i></dt> 
<dd>Remove a tag value from a configuration profile</dd> 
<dt><b>-s<b>,</b><b> --show</b></b></dt> 
<dd>Show the current profile settings</dd> 
<dt><b>--exists</b></dt> 
<dd>Checks if a configuration profile exists. Requires either <b>--config</b> or <b>--path</b>. Will exit with <i>0</i> if configuration profile is found, otherwise <i>1</i>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't display informative information when modifying the configuration profile.</dd> 
<dt><b>--dco</b><i> BOOL</i></dt> 
<dd>Enable kernel based Data Channel Offload. This moves the tunnelled network traffic to be handled inside the kernel. This improves the processing of the network traffic and moves the encryption, decryption and packet authentication for the tunnelled network traffic to be handled inside the kernel instead of begin passed via the OpenVPN client process in user space. <p>This option is only available if openvpn3-linux has been built with this support. It will also require the <i>ovpn-dco-v2</i> kernel module to be available.</p> </dd> 
<dt><b>--server-override</b><i> HOST</i></dt> 
<dd>Override the remote server hostname/IP address to connect against.</dd> 
<dt><b>--port-override</b><i> PORT</i></dt> 
<dd>Override the remote server port to connect against. Valid values: <b>1</b> to <b>65535</b>.</dd> 
<dt><b>--proto-override</b><i> PROTO</i></dt> 
<dd>Override the connection protocol. Valid values are <b>tcp</b> and <b>udp</b>.</dd> 
<dt><b>--ipv6</b><i> ARG</i></dt> 
<dd>Sets the IPv6 connect policy for the client. Valid values are <b>yes</b>, <b>no</b> and <b>default</b></dd> 
<dt><b>--persist-tun</b><i> BOOL</i></dt> 
<dd>Overrides the <b>--persist-tun</b> argument in the configuration profile. If set to true, the tun adapter will persist during the reconnect. If false, the tun adapter will be torn down before reconnects. Valid values are: <b>true</b>, <b>false</b></dd> 
<dt><b>--log-level</b><i> LEVEL</i></dt> 
<dd>Overrides the default log level. The default log level is <b>3</b> if the configuration file does not contain a <b>--verb</b> option. This override will take place over any other log verbosity settings. Valid values are between <b>1</b> and <b>6</b>.</dd> 
<dt><b>--dns-fallback-google</b><i> BOOL</i></dt> 
<dd>If set to true, the DNS resolver settings will include Google DNS servers. Valid values are: <b>true</b>, <b>false</b></dd> 
<dt><b>--dns-scope</b><i> SCOPE</i></dt> 
<dd>Defines the DNS query scope. This is currently only supported when enabling the <i><a href="/docs/linux/man/8-systemd-resolved/">systemd-resolved</a></i>(8) resolver support in <i>openvpn3-service-netcfg</i>(8). Supported values are:</dd>
</dl> <dl> 
<dt><b><b>global</b>: (default)</b></dt> 
<dd>The VPN service provided DNS server(s) will be used for all types of DNS queries.</dd> 
<dt><b><b>tunnel</b>:</b></dt> 
<dd>The VPN service provided DNS server(s) will only be used for queries for DNS domains pushed by the VPN service.</dd>
</dl> <dl> 
<dt><b><b>NOTE</b></b></dt> 
<dd>The DNS domains pushed by the VPN service may be queried by DNS servers with <i><a href="/docs/linux/man/8-systemd-resolved/">systemd-resolved</a></i>(8) service if their respective interfaces are configured to do global DNS queries. But other non-listed DNS domains will not be sent to this VPN service provider's DNS server.</dd>
</dl>
<dl> 
<dt><b>--dns-setup-disabled</b><i> BOOL</i></dt> 
<dd>If set to true, DNS settings will not be configured on the system. Valid values are: <b>true</b>, <b>false</b></dd> 
<dt><b>--dns-sync-lookup</b><i> BOOL</i></dt> 
<dd>If set to true, DNS lookups will happen synchronously. Valid values are: <b>true</b>, <b>false</b></dd> 
<dt><b>--enterprise-profile</b><i> PROFILE_NAME</i></dt> 
<dd>This enables device posture checks if the server requests it. The profile name need to match a device posture profile found in the <b>@DEVPOSTURE_PROFILEDIR@</b> directory. The <i>PROFILE_NAME</i> is without any file extension. For a successful device posture check, the profile must match the protocol the server side expects. This information need to be provided by your VPN server administrator.</dd> 
<dt><b>--auth-fail-retry</b><i> BOOL</i></dt> 
<dd>If set to true, the client will try to reconnect instead of disconnecting if authentication fails. Valid values are: <b>true</b>, <b>false</b></dd> 
<dt><b>--allow-compression</b><i> ARG</i></dt> 
<dd>This controls whether the client wants to allow compression on traffic between the client to the server. Valid argument values:</dd>
</dl> <dl> 
<dt><b><b>no</b>:</b></dt> 
<dd>Do not compress at all</dd> 
<dt><b><b>asym</b>:</b></dt> 
<dd>Only allow server to send compressed data</dd> 
<dt><b><b>yes</b>:</b></dt> 
<dd>Both client and server can use compression</dd>
</dl>
<dl> 
<dt><b>--enable-legacy-algorithms</b><i> BOOL</i></dt> 
<dd>By default, OpenVPN 3 Linux only expects to work with servers capable of doing AEAD ciphers on the data channel, such as AES-GCM or ChaCha20-Poly1305 (if supported by the TLS library). To connect to legacy servers not capable of AEAD ciphers on the data channel, it might help to enable legacy cipher algorithms.</dd> 
<dt><b>--tls-version-min</b><i> ARG</i></dt> 
<dd>Sets the minimum TLS version for the control channel. For this to be functional, the SSL/TLS library in use needs to support this restriction on both server and client. Valid argument values are:</dd>
</dl> <dl> 
<dt><b><b>tls_1_0</b>:</b></dt> 
<dd>Enforce minimum TLSv1.0</dd> 
<dt><b><b>tls_1_1</b>:</b></dt> 
<dd>Enforce minimum TLSv1.1</dd> 
<dt><b><b>tls_1_2</b>:</b></dt> 
<dd>Enforce minimum TLSv1.2</dd> 
<dt><b><b>tls_1_3</b>:</b></dt> 
<dd>Enforce minimum TLSv1.3. This is currently only supported by OpenSSL 1.1.1.</dd>
</dl>
<dl> 
<dt><b>--tls-cert-profile</b><i> ARG</i></dt> 
<dd>This sets the acceptable certificate and key parameters. Valid argument values are:</dd>
</dl> <dl> 
<dt><b><b>legacy</b>:</b></dt> 
<dd>Allows minimum 1024 bits RSA keys with certificates signed with SHA1.</dd> 
<dt><b><b>preferred</b>:</b></dt> 
<dd>Allows minimum 2048 bits RSA keys with certificates signed with SHA256 or higher. (default)</dd> 
<dt><b><b>suiteb</b>:</b></dt> 
<dd>This follows the NSA Suite-B specification.</dd>
</dl>
<dl> 
<dt><b>--proxy-host</b><i> PROXY-SERVER</i></dt> 
<dd>HTTP proxy to establish the VPN connection via.</dd> 
<dt><b>--proxy-port</b><i> PROXY-PORT</i></dt> 
<dd>Port where the HTTP proxy is available.</dd> 
<dt><b>--proxy-username</b><i> PROXY-USER</i></dt> 
<dd>Username to use for the HTTP proxy connection</dd> 
<dt><b>--proxy-password</b><i> PROXY-PASSWORD</i></dt> 
<dd>Password to use for the HTTP proxy connection</dd> 
<dt><b>--proxy-auth-cleartext</b><i> BOOL</i></dt> 
<dd>Allow HTTP proxy authentication to happen in clear-text. Valid values are: <b>true</b>, <b>false</b></dd> 
<dt><b>--automatic-restart</b><i> MODE</i></dt> 
<dd>Instructs the Session Manager how to handle sessions if the OpenVPN 3 Client process disappears unexpectedly. The <b>MODE</b> argument can be either <b>on-failure</b> to enable this feature or <b>no</b> to disable it. The default is <b>no</b>.</dd> 
<dt><b>--unset-override</b><i> OVERRIDE</i></dt> 
<dd>This removes an override setting from the configuration profile. The <b>OVERRIDE</b> value is the setting arguments enlisted here but without the leading <b>--</b>. For example, if <b>--tls-cert-profile suiteb</b> was set, it can be unset with <b>--unset-override tls-cert-profile</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-acl</b>(1) <b>openvpn3-config-import</b>(1) <b>openvpn3-configs-list</b>(1) <b>openvpn3-config-remove</b>(1)</p>
