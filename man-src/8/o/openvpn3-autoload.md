---
title: "openvpn3-autoload(8)"
name: "openvpn3-autoload"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-autoload/"
description: "openvpn3-autoload – OpenVPN 3 Linux - Automated configuration profile loader"
---

<p>openvpn3-autoload - OpenVPN 3 Linux - Automated configuration profile loader</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-autoload [ OPTIONS ]
openvpn3-autoload -h | --help</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>NOTE!</b></dt> 
<dd>This feature is deprecated in favour of the <b>openvpn3-session@.service</b> systemd unit. <p>Please see <i>openvpn3-systemd</i>(1) for more details.</p> </dd>
</dl><p>The <b>openvpn3-autoload</b> utility is used to automatically load and optionally start VPN configuration profiles from a specific directory. As the OpenVPN 3 Linux client provides fine grained control on both configuration profiles and VPN sessions which are managed outside the main configuration profile, the configuration profiles must be accompanied by a <i>.autoload</i> definition with local site-specific settings.</p>
<p>The <b>openvpn3-autoload</b> utility is provided with a <b>openvpn3-autoload.service</b> <i>systemd</i> unit file which can be enabled and will load configuration profiles located in <i>/etc/openvpn3/autoload</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Prints usage information and exits.</dd> 
<dt><b>--directory</b><i> DIR</i></dt> 
<dd>Required. Directory to look for configuration profiles</dd> 
<dt><b>--ignore-autostart</b></dt> 
<dd>Optional. Do not automatically start any VPN sessions which have been configured to start during loading.</dd>
</dl><h2>BACKGROUND</h2>
<p>Traditionally in the OpenVPN 2.x, configuration profiles can contains a lot of options which are both site/host independent and site/host specific. This creates a challenge when distributing configuration profiles, as a profile working for one device in one particular network might not work on a different device or network.</p>
<p>OpenVPN 3 provides a way how to split out the site/host dependent options from the main VPN configuration profile being provided by the VPN provider. In the OpenVPN 3 Linux client, these site/host specific settings are managed via <i>openvpn3 config-manage</i> for configuration profiles already imported. The <i>.autoload</i> configuration files is used to automate setting up these various options without any direct user interaction.</p> <h2>FILE FORMAT</h2>
<p>The file format is based on JSON formatting and will carry the <b>.autoload</b> extension instead of <b>.ovpn</b> or <b>.conf</b>. The <b>.autoload</b> file must be located in the same directory as the main configuration file. The base part of filename must be identical with the <b>.ovpn</b>/<b>.conf</b> file. Example: If the configuration profile is named <b>vpn-client.conf</b>, the <b>.autoload</b> file must be named <b>vpn-client.autoload</b>.</p> <h3>Main section</h3>
<p>The basic layout of an <b>.autoload</b> file is like this:</p> 
<pre>{
   &quot;autostart&quot;: BOOLEAN,
    &quot;name&quot;: &quot;string value&quot;,
    &quot;acl&quot;: {
        ...
    },
    &quot;crypto&quot;: {
        ...
    },
    &quot;remote&quot;: {
        ...
    },
    &quot;tunnel&quot;: {
        ...
    },
    &quot;user-auth&quot;: {
        ...
    }
}
</pre>
<h3>Attribute: autostart</h3>
<p>The <b>autostart</b> boolean declares if the configuration profile should be started once it has been imported into the OpenVPN 3 Configuration Manager. (Default: <b>false</b>)</p> <h3>Attribute: name</h3>
<p>By default, all automatically imported configuration profiles will use the complete profile filename, including the <b>.conf</b> or <b>.ovpn</b> file extension. If this attribute is set, this string will be used for the profile name instead of the filename on the filesystem. Beware that the configuration manager will accept duplicate profile names.</p> <h3>Section: acl</h3>
<p>The <b>acl</b> section declares several Access Control Level parameters of the imported configuration profile. Valid settings are:</p> 
<pre>&quot;acl&quot;: {
    &quot;public&quot;: BOOLEAN,
    &quot;locked-down&quot;: BOOLEAN,
    &quot;set-owner&quot;: UID
}
</pre>
<h3>Attribute acl:public</h3>
<p>The <b>public</b> element declares if this configuration profile is available for all users on the system or not. (Default: <b>false</b>)</p> <h3>Attribute: acl:locked-down</h3>
<p>By setting the <b>locked-down</b> element to <b>true</b>, users granted access can only start new tunnels with this profile but cannot look look at the information stored in the configuration profile. (Default: <b>false</b>)</p> <h3>Attribute: acl:set-owner</h3>
<p>By default all processed configuration profiles will be owned by the user who runs <b>openvpn3-autoload</b>. The root user on the system can re-assign the ownership of configuration profiles it imports, like when running this utility during the system boot. By providing the <b>set-owner</b> element with the UID of the user who should own this configuration profile, the ownership will be transferred. This is a feature only available by root.</p> <h3>Section: crypto</h3>
<p>The <b>crypto</b> section enables fine-tuning some of the configuration parameters related to the crypto layers of a VPN session.</p> 
<pre>&quot;crypto&quot;: {
    &quot;tls-params&quot;: {
        ...
    }
}
</pre>
<h3>Sub-Section: crypto:tls-params</h3>
<p>The <b>tls-params</b> sub-section further controls the TLS protocol parameters.</p> 
<pre>&quot;tls-params&quot;: {
    &quot;cert-profile&quot;: [ &quot;legacy&quot; | &quot;preferred&quot; | &quot;suiteb&quot; ],
    &quot;min-version&quot;: [ &quot;disabled&quot; | &quot;default&quot; | &quot;tls_1_0&quot; | &quot;tls_1_1&quot; | &quot;tls_1_2&quot; | &quot;tls_1_3&quot; ]
}
</pre>
<h3>Attribute: crypto:tls-params:cert-profile</h3>
<p>The <b>cert-profile</b> declares the security level of the TLS channel. Valid values are:</p> <dl> 
<dt><b><b>legacy</b></b></dt> 
<dd>Allows minimum 1024 bits RSA keys with certificates signed with SHA1.</dd> 
<dt><b><b>preferred</b></b></dt> 
<dd>Allows minimum 2048 bits RSA keys with certificates signed with SHA256 or higher.</dd> 
<dt><b><b>suiteb</b></b></dt> 
<dd>This follows the NSA Suite-B specification.</dd>
</dl><h3>Attribute: crypto:tls-params:min-version</h3>
<p>The <b>min-version</b> defines the minimum TLS version being accepted by the client. Valid values are:</p> <dl> 
<dt><b><b>disabled</b></b></dt> 
<dd>No minimum version is defined nor required</dd> 
<dt><b><b>default</b></b></dt> 
<dd>Uses the default minimum version the SSL library defines</dd> 
<dt><b><b>tls_1_0</b></b></dt> 
<dd>Requires at least TLSv1.0</dd> 
<dt><b><b>tls_1_1</b></b></dt> 
<dd>Requires at least TLSv1.1</dd> 
<dt><b><b>tls_1_2</b></b></dt> 
<dd>Requires at least TLSv1.2</dd> 
<dt><b><b>tls_1_3</b></b></dt> 
<dd>Requires at least TLSv1.3</dd>
</dl><h3>Section: remote</h3>
<p>Settings in this section is related to the connection to the remote server. It does not support different settings per remote server but is shared for all the remote servers enlisted in the main configuration file.</p> 
<pre>&quot;remote&quot;: {
        &quot;proto-override&quot;: [ &quot;udp&quot; | &quot;tcp&quot; ],
        &quot;port-override&quot;: PORT_NUM,
        &quot;timeout&quot;: SECONDS,
        &quot;compression&quot;: [ &quot;no&quot; | &quot;yes&quot; | &quot;asym&quot; ],
        &quot;proxy&quot;: {
            ...
        }
}
</pre>
<h3>Attribute: remote:protocol-override</h3>
<p>This forces the VPN client to connect using the given protocol. Valid values are <b>tcp</b> or <b>udp</b>.</p> <h3>Attribute remote:port-override</h3>
<p>Port number to use instead of the port number defined in the VPN configuration profile. It must be an integer between <b>0</b> and <b>65535</b>.</p> <h3>Attribute: remote:timeout</h3>
<p>An unsigned integer defining how long to wait before trying the next remote entry enlisted in the VPN configuration profile.</p> <h3>Attribute: remote:compression</h3>
<p>Controls how compression settings for the data channel. Valid values are:</p> <dl> 
<dt><b><b>no</b></b></dt> 
<dd>Compression is disabled</dd> 
<dt><b><b>yes</b></b></dt> 
<dd>Compression is enabled in both directions</dd> 
<dt><b><b>asym</b></b></dt> 
<dd>Compression is only enabled for traffic sent from the remote side to the local side.</dd>
</dl><h3>Sub-section: remote:proxy</h3>
<p>This sub-section configures the client to start the connection via an HTTP proxy server.</p> 
<pre>&quot;proxy&quot;: {
        &quot;host&quot;: &quot;proxy-server-name&quot;,
        &quot;port&quot;: &quot;proxy-port&quot;,
        &quot;username&quot;: &quot;proxy-username&quot;,
        &quot;password&quot;: &quot;proxy-password&quot;,
        &quot;allow-plain-text&quot;: BOOLEAN
}
</pre>
<h3>Attribute: remote:proxy:host</h3>
<p>String containing the hostname of the HTTP proxy</p> <h3>Attribute: remote:proxy:port</h3>
<p>Unsigned integer defining the port to use when connecting to the proxy server</p> <h3>Attribute: remote:proxy:username</h3>
<p>If the proxy server requires user authentication, this need to contain a string with the proxy username to use.</p> <h3>Attribute: remote:proxy:password</h3>
<p>If the proxy server requires user authentication, this need to contain a string with the password to use.</p> <h3>Attribute: remote:proxy:allow-plain-text</h3>
<p>Boolean flag enabling or disabling the OpenVPN 3 client to transport the proxy username/password unencrypted. Default: <b>false</b></p> <h3>Section: tunnel</h3>
<p>The tunnel section defines settings related to the tunnel interface. On some platforms this interacts directly with a tun/tap interface while other platforms may pass these settings via VPN API provided by the platform.</p> 
<pre>&quot;tunnel&quot;: {
        &quot;ipv6&quot;: [ &quot;yes&quot; | &quot;no&quot; | &quot;default&quot; ],
        &quot;persist&quot;: BOOLEAN,
        &quot;dns-fallback&quot;: [ &quot;google&quot; ],
        &quot;dns-setup-disabled&quot;: BOOLEAN
    }
</pre>
<h3>Attribute: tunnel:ipv6</h3>
<p>Enable or disable the IPv6 capability on the tunnel interface. This can be a string which must contain one of these values:</p> <dl> 
<dt><b><b>yes</b></b></dt> 
<dd>IPv6 capability is enabled and will be configured if the server sends IPv6 configuration details</dd> 
<dt><b><b>no</b></b></dt> 
<dd>IPv6 capability is disabled and will not be configured, regardless of what the server provides of IPv6 configuration details</dd> 
<dt><b><b>default</b></b></dt> 
<dd>Make use of IPv6 if the platform supports it</dd>
</dl><h3>Attribute: tunnel:persist</h3>
<p>Boolean flag which enables the persistent tunnel interface behaviour. This is related to whether the tunnel interface will be torn down and re-established during re-connections or restarts of the VPN tunnel. If set to <b>true</b>, the tunnel interface is preserved during such events.</p> <h3>Attribute: tunnel:dns-fallback</h3>
<p>This makes the VPN client configure an additional fallback DNS server on the system. Valid strings are:</p> <dl> 
<dt><b><b>google</b></b></dt> 
<dd>Configures the system to use <b>8.8.8.8</b> and <b>8.8.4.4</b> as fallback DNS servers</dd>
</dl><h3>Attribute: dns-scope</h3>
<p>Defines the DNS query scope. This is currently only supported when enabling the <i><a href="/docs/linux/man/8-systemd-resolved/">systemd-resolved</a></i>(8) resolver support in <i>openvpn3-service-netcfg</i>(8). Supported values are:</p> <dl> 
<dt><b><b>global</b>: (default)</b></dt> 
<dd>The VPN service provided DNS server(s) will be used for all types of DNS queries.</dd> 
<dt><b><b>tunnel</b>:</b></dt> 
<dd>The VPN service provided DNS server(s) will only be used for queries for DNS domains pushed by the VPN service.</dd>
</dl> <dl> 
<dt><b><b>NOTE</b></b></dt> 
<dd>The DNS domains pushed by the VPN service may be queried by DNS servers with <i><a href="/docs/linux/man/8-systemd-resolved/">systemd-resolved</a></i>(8) service if their respective interfaces are configured to do global DNS queries. But other non-listed DNS domains will not be sent to this VPN service provider's DNS server.</dd>
</dl>
<h3>Attribute: dns-setup-disabled</h3>
<p>Controls whether DNS configurations in the VPN configuration profile or DNS settings sent from the server will be applied on the system or not. (Default: <b>false</b>)</p> <h3>Section: user-auth</h3>
<p>This section is only important if the server uses user authentication methods other than certificate based authentication and this section is only used if the <b>autostart</b> attribute is set to <b>true</b>. This is used to automate the client connection as much as possible.</p> 
<pre>&quot;user-auth&quot;: {
    &quot;autologin&quot;: BOOLEAN,
    &quot;username&quot;: &quot;string value&quot;,
    &quot;password&quot;: &quot;string value&quot;,
    &quot;pk_passphrase&quot;: &quot;string value&quot;,
    &quot;dynamic_challenge&quot;: &quot;string value&quot;
}
</pre>
<h3>Attribute: user-auth:autologin</h3>
<p>If set to <b>true</b>, the client will not ask for username/password as it is expected that the VPN configuration profile carries the needed settings providing the identity towards the server. (Default: <b>false</b>)</p> <h3>Attribute: user-auth:username</h3>
<p>String containing the username to authenticate as.</p> <h3>Attribute: user-auth:password</h3>
<p>String containing the password used for the authentication.</p> <h3>Attribute: user-auth:pk_passphrase</h3>
<p>String containing the private key passphrase, which is needed if the private key in the VPN configuration profile is encrypted.</p> <h3>Attribute: user-auth:dynamic_challenge</h3>
<p>The server might ask the client for a dynamic challenge. If the expected response is static, the static response can be put here. If the server expects an OTP token code or similarly dynamic changing input, the VPN configuration profile is not suitable for <b>autostart</b>.</p> <h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-config-manage</b>(1) <b>openvpn3-config-manage</b>(1) <b>openvpn3-systemd</b>(1)</p>
