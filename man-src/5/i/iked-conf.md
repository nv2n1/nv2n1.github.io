---
title: "iked.conf(5)"
name: "iked-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-iked-conf/"
description: "iked.conf – IKEv2 configuration file"
---

<p><code>iked.conf</code> – IKEv2 configuration file</p> <h2>DESCRIPTION</h2>
<p><code>iked.conf</code> is the configuration file for iked(8), the Internet Key Exchange version 2 (IKEv2) daemon for IPsec. IPsec itself is a pair of protocols: Encapsulating Security Payload (ESP), which provides integrity and confidentiality; and Authentication Header (AH), which provides integrity. The IPsec protocol itself is described in <a href="/docs/linux/man/4-ipsec/">ipsec</a>(4).</p>
<p>In its most basic form, a flow is established between hosts and/or networks, and then Security Associations (SA) are established, which detail how the desired protection will be achieved. IPsec uses flows to determine whether to apply security services to an IP packet or not. iked(8) is used to set up flows and establish SAs automatically, by specifying ‘ikev2’ policies in <code>iked.conf</code> (see AUTOMATIC KEYING POLICIES, below).</p>
<p>Alternative methods of setting up flows and SAs are also possible using manual keying or automatic keying using the older ISAKMP/Oakley a.k.a. IKEv1 protocol. Manual keying is not recommended, but can be convenient for quick setups and testing. See <a href="/docs/linux/man/5-ipsec-conf/">ipsec.conf</a>(5) and isakmpd(8) for more information about manual keying and ISAKMP support.</p> <h2>IKED.CONF FILE FORMAT</h2>
<p><code>iked.conf</code> is divided into three main sections:</p>
<dl> 
<dt><b>Macros</b></dt> 
<dd>User-defined macros may be defined and used later, simplifying the configuration file.</dd> 
<dt><b>Global Configuration</b></dt> 
<dd>Global settings for iked(8).</dd> 
<dt><b>Automatic Keying Policies</b></dt> 
<dd>Policies to set up IPsec flows and SAs automatically.</dd>
</dl>
<p>Lines beginning with ‘#’ and empty lines are regarded as comments, and ignored. Lines may be split using the ‘\’ character.</p>
<p>Argument names not beginning with a letter, digit, or underscore must be quoted.</p>
<p>Addresses can be specified in CIDR notation (matching netblocks), as symbolic host names, interface names, or interface group names.</p>
<p>Additional configuration files can be included with the <code>include</code> keyword, for example:</p> <pre>include &quot;/etc/macros.conf&quot;</pre> <p>Certain parameters can be expressed as lists, in which case iked(8) generates all the necessary flow combinations. For example:</p> <pre>ikev2 esp proto { tcp, udp } \
	from 192.168.1.1 to 10.0.0.18 \
	peer 192.168.10.1</pre> <h2>MACROS</h2>
<p>Macros can be defined that will later be expanded in context. Macro names must start with a letter, digit, or underscore, and may contain any of those characters. Macro names may not be reserved words (for example <code>flow</code>, <code>from</code>, <code>esp</code>). Macros are not expanded inside quotes.</p>
<p>For example:</p> <pre>remote_gw = &quot;192.168.3.12&quot;
ikev2 esp from 192.168.7.0/24 to 192.168.8.0/24 peer $remote_gw</pre> <h2>GLOBAL CONFIGURATION</h2>
<p>Here are the settings that can be set globally:</p>
<dl> 
<dt><code>set active</code></dt> 
<dd>Set iked(8) to global active mode. In active mode the per-policy <var>mode</var> setting is respected. iked(8) will initiate policies set to <var>active</var> and wait for incoming requests for policies set to <var>passive</var>. This is the default.</dd> 
<dt><code>set passive</code></dt> 
<dd>Set iked(8) to global passive mode. In passive mode no packets are sent to peers and no connections are initiated by iked(8), even for <var>active</var> policies. This option is used for setups using sasyncd(8) and <a href="/docs/linux/man/4-carp/">carp</a>(4) to provide redundancy. iked(8) will run in passive mode until sasyncd has determined that the host is the master and can switch to active mode.</dd> 
<dt><code>set couple</code></dt> 
<dd>Load the negotiated security associations (SAs) and flows into the kernel. This is the default.</dd> 
<dt><code>set decouple</code></dt> 
<dd>Don't load the negotiated SAs and flows from the kernel. This mode is only useful for testing and debugging.</dd> 
<dt><code>set dpd_check_interval</code> <var>time</var></dt> 
<dd>Specify the liveness check interval, in seconds. Setting <var>time</var> to 0 disables DPD. The default value is 60 seconds.</dd> 
<dt><code>set enforcesingleikesa</code></dt> 
<dd>Allow only a single active IKE SA for each <code>dstid</code>. When a new SA with the same <code>dstid</code> is established, it replaces the old SA.</dd> 
<dt><code>set noenforcesingleikesa</code></dt> 
<dd>Don't limit the number of IKE SAs per <code>dstid</code>. This is the default.</dd> 
<dt><code>set fragmentation</code></dt> 
<dd>Enable IKEv2 Message Fragmentation (RFC 7383) support. This allows IKEv2 to operate in environments that might block IP fragments.</dd> 
<dt><code>set nofragmentation</code></dt> 
<dd>Disables IKEv2 Message Fragmentation support. This is the default.</dd> 
<dt><code>set mobike</code></dt> 
<dd>Enable MOBIKE (RFC 4555) support. This is the default. MOBIKE allows the peer IP address to be changed for IKE and IPsec SAs. Currently iked(8) only supports MOBIKE when acting as a responder.</dd> 
<dt><code>set nomobike</code></dt> 
<dd>Disables MOBIKE support.</dd> 
<dt><code>set cert_partial_chain</code></dt> 
<dd>Allow partial certificate chain if at least one certificate is a trusted CA from /etc/iked/ca/.</dd> 
<dt><code>set ocsp</code> <var>URL</var> [<code>tolerate</code> <var>time</var> [<code>maxage</code> <var>time</var>]]</dt> 
<dd>Enable OCSP and set the fallback URL of the OCSP responder. This fallback will be used if the trusted CA from /etc/iked/ca/ does not have an OCSP-URL extension. The matching responder certificates have to be placed in /etc/iked/ocsp/responder.crt. <p>The optional <code>tolerate</code> parameter specifies how much the OCSP response attribute ‘thisUpdate’ may be in the future and how much ‘nextUpdate’ may be in the past, with respect to the local time. The optional <code>maxage</code> parameter specifies how much ‘thisUpdate’ may be in the past. If <code>tolerate</code> is set to 0 then the times are not verified at all. This is the default setting.</p> </dd> 
<dt><code>set vendorid</code></dt> 
<dd>Send OpenIKED Vendor ID payload. This is the default.</dd> 
<dt><code>set novendorid</code></dt> 
<dd>Don't send a Vendor ID payload.</dd> 
<dt><code>user</code> <var>name password</var></dt> 
<dd>iked(8) supports user-based authentication by tunneling the Extensible Authentication Protocol (EAP) over IKEv2. In its most basic form, the users will be authenticated against a local, integrated password database that is configured with the <code>user</code> lines in <code>iked.conf</code> and the <var>name</var> and <var>password</var> arguments. The password has to be specified in plain text which is required to support different challenge-based EAP methods like EAP-MD5 or EAP-MSCHAPv2.</dd>
</dl> <h2>AUTOMATIC KEYING POLICIES</h2>
<p>This section is used to configure policies that will be used by iked(8) to set up flows and SAs automatically. Some examples of setting up automatic keying:</p> <pre># Set up a VPN:
# First between the gateway machines 192.168.3.1 and 192.168.3.2
# Second between the networks 10.1.1.0/24 and 10.1.2.0/24
ikev2 esp from 192.168.3.1 to 192.168.3.2
ikev2 esp from 10.1.1.0/24 to 10.1.2.0/24 peer 192.168.3.2</pre> <p>For incoming connections from remote peers, the policies are evaluated in sequential order, from first to last. The last matching policy decides what action is taken; if no policy matches the connection, the default action is to ignore the connection attempt or to use the <var>default</var> policy, if set. See the EXAMPLES section for a detailed example of the policy evaluation.</p>
<p>The first time an IKEv2 connection matches a policy, an IKE SA is created; for subsequent packets the connection is identified by the IKEv2 parameters that are stored in the SA without evaluating any policies. After the connection is closed or times out, the IKE SA is automatically removed.</p>
<p>The commands are as follows:</p>
<dl> 
<dt><code>ikev2</code> [<var>name</var>]</dt> 
<dd>The mandatory <code>ikev2</code> keyword will identify an IKEv2 automatic keying policy. <var>name</var> is an optional arbitrary string identifying the policy. The name should only occur once in <code>iked.conf</code> or any included files. If omitted, a name will be generated automatically for the policy.  </dd> 
<dt>[<var>eval</var>]</dt> 
<dd>The <var>eval</var> option modifies the policy evaluation for this policy. It can be one of <var>quick</var>, <var>skip</var> or <var>default</var>. If a new incoming connection matches a policy with the <var>quick</var> option set, that policy is considered the last matching policy, and evaluation of subsequent policies is skipped. The <var>skip</var> option will disable evaluation of this policy for incoming connections. The <var>default</var> option sets the default policy and should only be specified once.  </dd> 
<dt>[<var>mode</var>]</dt> 
<dd><var>mode</var> specifies the IKEv2 mode to use: one of <var>passive</var> or <var>active</var>. When <var>passive</var> is specified, iked(8) will not immediately start negotiation of this tunnel, but wait for an incoming request from the remote peer. When <var>active</var> is specified, negotiation will be started at once. If omitted, <var>passive</var> mode will be used.  </dd> 
<dt>[<var>ipcomp</var>]</dt> 
<dd>The keyword <var>ipcomp</var> specifies that ipcomp(4), the IP Payload Compression protocol, is negotiated in addition to encapsulation. The optional compression is applied before packets are encapsulated. IPcomp must be enabled in the kernel:  <p><code># sysctl net.inet.ipcomp.enable=1</code></p>  </dd> 
<dt>[<var>tmode</var>]</dt> 
<dd><var>tmode</var> describes the encapsulation mode to be used. Possible modes are <var>tunnel</var> and <var>transport</var>; the default is <var>tunnel</var>.  </dd> 
<dt>[<var>natt</var>]</dt> 
<dd><var>natt</var> forces negotiation of NAT-Traversal after the initial handshake.  </dd> 
<dt>[<var>encap</var>]</dt> 
<dd><var>encap</var> specifies the encapsulation protocol to be used. Possible protocols are <var>esp</var> and <var>ah</var>; the default is <var>esp</var>.  </dd> 
<dt>[<var>af</var>]</dt> 
<dd>This policy only applies to endpoints of the specified address family which can be either <var>inet</var> or <var>inet6</var>. This only matters for IKEv2 endpoints and does not restrict the traffic selectors to negotiate flows with different address families, e.g. IPv6 flows negotiated by IPv4 endpoints.  </dd> 
<dt><code>proto</code> <var>protocol</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>proto</code> <code>{</code> <var>protocol ...</var> <code>}</code></dt> 
<dd>The optional <code>proto</code> parameter restricts the flow to a specific IP protocol. Common protocols are <a href="/docs/linux/man/4-icmp/">icmp</a>(4), <a href="/docs/linux/man/4-tcp/">tcp</a>(4), and <a href="/docs/linux/man/4-udp/">udp</a>(4). For a list of all the protocol name to number mappings used by iked(8), see the file /etc/protocols. <p>Multiple <var>protocol</var> entries can be specified, separated by commas or whitespace, if enclosed in curly brackets:</p> <pre>proto { tcp, udp }</pre>  </dd> 
<dt><code>rdomain</code> <var>number</var></dt> 
<dd>Specify a different routing domain for unencrypted traffic. The resulting IPsec SAs will match outgoing packets in the specified <code>rdomain</code> <var>number</var> and move the encrypted packets to the rdomain the iked(8) instance is running in. Vice versa, incoming <a href="/docs/linux/man/4-ipsec/">ipsec</a>(4) traffic is moved to <code>rdomain</code> <var>number</var> after decryption.  </dd> 
<dt><code>from</code> <var>src</var> [<code>port</code> <var>sport</var>] [(<var>srcnat</var>)] <code>to</code> <var>dst</var> [<code>port</code> <var>dport</var>]</dt> 
<dd>Specify one or more traffic selectors for this policy which will be used to negotiate the IPsec flows between the IKEv2 peers. During the negotiation, the peers may decide to narrow a flow to a subset of the configured traffic selector networks to match the policies on each side. <p>Each traffic selector will apply for packets with source address <var>src</var> and destination address <var>dst</var>. If the <var>src</var> argument specifies a fictional source ID, the <var>srcnat</var> parameter can be used to specify the actual source address. This can be used in outgoing NAT/BINAT scenarios as described below. The keyword <var>any</var> will match any address (i.e. 0.0.0.0/0 and ::/0). If the <code>config address</code> option is specified, the <var>dynamic</var> keyword can be used to create flows from or to the dynamically assigned address.</p> <p>The optional <code>port</code> modifiers restrict the traffic selectors to the specified ports. They are only valid in conjunction with the <a href="/docs/linux/man/4-tcp/">tcp</a>(4) and <a href="/docs/linux/man/4-udp/">udp</a>(4) protocols. Ports can be specified by number or by name. For a list of all port name to number mappings used by ipsecctl(8), see the file /etc/services.</p>  </dd> 
<dt><code>local</code> <var>localip</var> <code>peer</code> <var>remote</var></dt> 
<dd>The <code>local</code> parameter specifies the address or FQDN of the local endpoint. Unless the gateway is multi-homed or uses address aliases, this option is generally not needed. <p>The <code>peer</code> parameter specifies the address or FQDN of the remote endpoint. For host-to-host connections where <var>dst</var> is identical to <var>remote</var>, this option is generally not needed as it will be set to <var>dst</var> automatically. If it is not specified or if the keyword <var>any</var> is given, the default peer is used.</p>  </dd> 
<dt><code>ikesa</code> <code>auth</code> <var>algorithm</var> <code>enc</code> <var>algorithm</var> <code>prf</code> <var>algorithm</var> <code>group</code> <var>group</var></dt> 
<dd>These parameters define the mode and cryptographic transforms to be used for the IKE SA negotiation, also known as phase 1. The IKE SA will be used to authenticate the machines and to set up an encrypted channel for the IKEv2 protocol. <p>Possible values for <code>auth</code>, <code>enc</code>, <code>prf</code>, <code>group</code>, and the default proposals are described below in CRYPTO TRANSFORMS. If omitted, iked(8) will use the default proposals for the IKEv2 protocol.</p> <p>The keyword <code>ikesa</code> can be used multiple times as a delimiter between IKE SA proposals. The order of the proposals depend on the order in the configuration. The keywords <code>auth</code>, <code>enc</code>, <code>prf</code> and <code>group</code> can be used multiple times within a single proposal to configure multiple crypto transforms.</p>  </dd> 
<dt><code>childsa</code> <code>auth</code> <var>algorithm</var> <code>enc</code> <var>algorithm</var> <code>group</code> <var>group</var> <code>esn</code></dt> 
<dd>These parameters define the cryptographic transforms to be used for the Child SA negotiation, also known as phase 2. Each Child SA will be used to negotiate the actual IPsec SAs. The initial Child SA is always negotiated with the initial IKEv2 key exchange; additional Child SAs may be negotiated with additional Child SA key exchanges for an established IKE SA. <p>Possible values for <code>auth</code>, <code>enc</code>, <code>group</code>, <code>esn</code>, and the default proposals are described below in CRYPTO TRANSFORMS. If omitted, iked(8) will use the default proposals for the ESP or AH protocol.</p> <p>The <code>group</code> option will only be used to enable Perfect Forward Secrecy (PFS) for additional Child SAs exchanges that are not part of the initial key exchange.</p> <p>The keyword <code>childsa</code> can be used multiple times as a delimiter between Child SA proposals. The order of the proposals depend on the order in the configuration. The keywords <code>auth</code>, <code>enc</code> and <code>group</code> can be used multiple times within a single proposal to configure multiple crypto transforms.</p>  </dd> 
<dt><code>srcid</code> <var>string</var> <code>dstid</code> <var>string</var></dt> 
<dd><code>srcid</code> defines an ID of type “FQDN”, “ASN1_DN”, “IPV4”, “IPV6”, or “UFQDN” that will be used by iked(8) as the identity of the local peer. If the argument is an email address (reyk@example.com), iked(8) will use UFQDN as the ID type. The ASN1_DN type will be used if the string starts with a slash ‘/’ (/C=DE/../CN=10.0.0.1/emailAddress=reyk@example.com). If the argument is an IPv4 address or a compressed IPv6 address, the ID types IPV4 or IPV6 will be used. Anything else is considered to be an FQDN. <p>If <code>srcid</code> is omitted, the default is to use the hostname of the local machine, see <a href="/docs/linux/man/1-hostname/">hostname</a>(1) to set or print the hostname.</p> <p><code>dstid</code> is similar to <code>srcid</code>, but instead specifies the ID to be used by the remote peer.</p>  </dd> 
<dt><code>ikelifetime</code> <var>time</var></dt> 
<dd>The optional <code>ikelifetime</code> parameter defines the IKE SA expiration timeout by the <var>time</var> SA was created. A zero value disables active IKE SA rekeying. This is the default. <p>The accepted format of the <var>time</var> specification is described below.</p>  </dd> 
<dt><code>lifetime</code> <var>time</var> [<code>bytes</code> <var>bytes</var>]</dt> 
<dd>The optional <code>lifetime</code> parameter defines the Child SA expiration timeout by the <var>time</var> SA was in use and by the number of <var>bytes</var> that were processed using the SA. Default values are 3 hours and 4 gigabytes which means that SA will be rekeyed before reaching the time limit or 4 gigabytes of data will pass through. Zero values disable rekeying. <p>Several unit specifiers are recognized (ignoring case): ‘<code>m</code>’ and ‘<code>h</code>’ for minutes and hours, and ‘<code>K</code>’, ‘<code>M</code>’ and ‘<code>G</code>’ for kilo-, mega- and gigabytes accordingly.</p> <p>Rekeying must happen at least several times a day as IPsec security heavily depends on frequent key renewals.</p>  </dd> 
<dt>[<var>ikeauth</var>]</dt> 
<dd>Specify a method to be used to authenticate the remote peer. iked(8) will automatically determine a method based on public keys or certificates configured for the peer. <var>ikeauth</var> can be used to override this behaviour. Non-psk modes will require setting up certificates and RSA or ECDSA public keys; see iked(8) for more information.  <dl> 
<dt><code>eap</code> <var>type</var></dt> 
<dd>Use EAP to authenticate the initiator. The only supported EAP <var>type</var> is currently <var>MSCHAP-V2</var>. The responder will use RSA public key authentication.</dd> 
<dt><code>ecdsa256</code></dt> 
<dd>Use ECDSA with a 256-bit elliptic curve key and SHA2-256 for authentication.</dd> 
<dt><code>ecdsa384</code></dt> 
<dd>Use ECDSA with a 384-bit elliptic curve key and SHA2-384 for authentication.</dd> 
<dt><code>ecdsa521</code></dt> 
<dd>Use ECDSA with a 521-bit elliptic curve key and SHA2-512 for authentication.</dd> 
<dt><code>psk</code> <var>string</var></dt> 
<dd>Use a pre-shared key <var>string</var> or hex value (starting with 0x) for authentication.</dd> 
<dt><code>psk file</code> <var>path</var></dt> 
<dd>Use a pre-shared hex key (without leading 0x) read from <var>path</var> for authentication.</dd> 
<dt><code>rfc7427</code></dt> 
<dd>Only use RFC 7427 signatures for authentication. RFC 7427 signatures currently only support SHA2-256 as the hash.</dd> 
<dt><code>rsa</code></dt> 
<dd>Use RSA public key authentication with SHA1 as the hash.</dd> </dl> <p>The default is to allow any signature authentication.</p>  </dd> 
<dt><code>config</code> <var>option address</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>request</code> <var>option address</var></dt> 
<dd>Request or serve one or more optional configuration payloads (CP). The configuration <var>option</var> can be one of the following with the expected address format:  <dl> 
<dt><code>address</code> <var>address</var></dt> 
<dd>Assign a static address on the internal network.</dd> 
<dt><code>address</code> <var>address/prefix</var></dt> 
<dd>Assign a dynamic address on the internal network. The address will be assigned from an address pool with the size specified by <var>prefix</var>.</dd> 
<dt><code>netmask</code> <var>netmask</var></dt> 
<dd>The IPv4 netmask of the internal network.</dd> 
<dt><code>name-server</code> <var>address</var></dt> 
<dd>The DNS server address within the internal network.</dd> 
<dt><code>netbios-server</code> <var>address</var></dt> 
<dd>The NetBIOS name server (WINS) within the internal network. This option is provided for compatibility with legacy clients.</dd> 
<dt><code>dhcp-server</code> <var>address</var></dt> 
<dd>The address of an internal DHCP server for further configuration.</dd> 
<dt><code>protected-subnet</code> <var>address/prefix</var></dt> 
<dd>The address of an additional IPv4 or IPv6 subnet reachable over the gateway. This option is used to notify the peer of a subnet behind the gateway (that might require a second SA). Networks specified in this SA's &quot;from&quot; or &quot;to&quot; options do not need to be included.</dd> 
<dt><code>access-server</code> <var>address</var></dt> 
<dd>The address of an internal remote access server.</dd> </dl>  </dd> 
<dt><code>iface</code> <var>interface</var></dt> 
<dd>Enable automatic network configuration as initiator. Received addresses, routes and nameservers will be installed on the specified <var>interface</var>.  </dd> 
<dt><code>tag</code> <var>string</var></dt> 
<dd>Add a <a href="/docs/linux/man/4-pf/">pf</a>(4) tag to all packets of IPsec SAs created for this connection. This will allow matching packets for this connection by defining rules in pf.conf(5) using the <code>tagged</code> keyword. <p>The following variables can be used in tags to include information from the remote peer on runtime:</p>  <dl> 
<dt><var>$id</var></dt> 
<dd>The <code>dstid</code> that was proposed by the remote peer to identify itself. It will be expanded to <var>id-value</var>, e.g. <var>FQDN/foo.example.com</var>. To limit the size of the derived tag, iked(8) will extract the common name ‘CN=’ from ASN1_DN IDs, for example <var>ASN1_ID//C=DE/../CN=10.1.1.1/..</var> will be expanded to <var>10.1.1.1</var>.</dd> 
<dt><var>$eapid</var></dt> 
<dd>For a connection using EAP, the identity (username) used by the remote peer.</dd> 
<dt><var>$domain</var></dt> 
<dd>Extract the domain from IDs of type FQDN, UFQDN or ASN1_DN.</dd> 
<dt><var>$name</var></dt> 
<dd>The name of the IKEv2 policy that was configured in <code>iked.conf</code> or automatically generated by iked(8).</dd> </dl> <p>For example, if the ID is <var>FQDN/foo.example.com</var> or <var>UFQDN/user@example.com</var>, “ipsec-$domain” expands to “ipsec-example.com”. The variable expansion for the <var>tag</var> directive occurs only at runtime (not when the file is parsed) and must be quoted, or it will be interpreted as a macro.</p>  </dd> 
<dt><code>tap</code> <var>interface</var></dt> 
<dd>Send the decapsulated IPsec traffic to the specified <a href="/docs/linux/man/4-enc/">enc</a>(4) <var>interface</var> instead of <var>enc0</var> for filtering and monitoring. The traffic will be blocked if the specified <var>interface</var> does not exist.</dd>
</dl> <h2>PACKET FILTERING</h2>
<p>IPsec traffic appears unencrypted on the <a href="/docs/linux/man/4-enc/">enc</a>(4) interface and can be filtered accordingly using the OpenBSD packet filter, <a href="/docs/linux/man/4-pf/">pf</a>(4). The grammar for the packet filter is described in pf.conf(5).</p>
<p>The following components are relevant to filtering IPsec traffic:</p>
<dl> 
<dt>external interface</dt> 
<dd>Interface for IKE traffic and encapsulated IPsec traffic.</dd> 
<dt>proto udp port 500</dt> 
<dd>IKE traffic on the external interface.</dd> 
<dt>proto udp port 4500</dt> 
<dd>IKE NAT-Traversal traffic on the external interface.</dd> 
<dt>proto ah | esp</dt> 
<dd>Encapsulated IPsec traffic on the external interface.</dd> 
<dt>enc0</dt> 
<dd>Default interface for outgoing traffic before it's been encapsulated, and incoming traffic after it's been decapsulated. State on this interface should be interface bound; see <a href="/docs/linux/man/4-enc/">enc</a>(4) for further information.</dd> 
<dt>proto ipencap</dt> 
<dd>[tunnel mode only] IP-in-IP traffic flowing between gateways on the enc0 interface.</dd> 
<dt>tagged ipsec-example.org</dt> 
<dd>Match traffic of IPsec SAs using the <code>tag</code> keyword.</dd>
</dl>
<p>If the filtering rules specify to block everything by default, the following rule would ensure that IPsec traffic never hits the packet filtering engine, and is therefore passed:</p> <pre>set skip on enc0</pre> <p>In the following example, all traffic is blocked by default. IPsec-related traffic from gateways {192.168.3.1, 192.168.3.2} and networks {10.0.1.0/24, 10.0.2.0/24} is permitted.</p> <pre>block on ix0
block on enc0

pass  in on ix0 proto udp from 192.168.3.2 to 192.168.3.1 \
	port {500, 4500}
pass out on ix0 proto udp from 192.168.3.1 to 192.168.3.2 \
	port {500, 4500}

pass  in on ix0 proto esp from 192.168.3.2 to 192.168.3.1
pass out on ix0 proto esp from 192.168.3.1 to 192.168.3.2

pass  in on enc0 proto ipencap from 192.168.3.2 to 192.168.3.1 \
	keep state (if-bound)
pass out on enc0 proto ipencap from 192.168.3.1 to 192.168.3.2 \
	keep state (if-bound)
pass  in on enc0 from 10.0.2.0/24 to 10.0.1.0/24 \
	keep state (if-bound)
pass out on enc0 from 10.0.1.0/24 to 10.0.2.0/24 \
	keep state (if-bound)</pre> <p><a href="/docs/linux/man/4-pf/">pf</a>(4) has the ability to filter IPsec-related packets based on an arbitrary <i>tag</i> specified within a ruleset. The tag is used as an internal marker which can be used to identify the packets later on. This could be helpful, for example, in scenarios where users are connecting in from differing IP addresses, or to support queue-based bandwidth control, since the enc0 interface does not support it.</p>
<p>The following pf.conf(5) fragment uses queues for all IPsec traffic with special handling for developers and employees:</p> <pre>queue std on ix0 bandwidth 100M
queue   deflt parent std bandwidth 10M default
queue   developers parent std bandwidth 75M
queue   employees parent std bandwidth 5M
queue   ipsec parent std bandwidth 10M

pass out on ix0 proto esp set queue ipsec

pass out on ix0 tagged ipsec-developers.example.com \
	set queue developers
pass out on ix0 tagged ipsec-employees.example.com \
	set queue employees</pre> <p>The following example assigns the tags in the <code>iked.conf</code> configuration and also sets an alternative <a href="/docs/linux/man/4-enc/">enc</a>(4) device:</p> <pre>ikev2 esp from 10.1.1.0/24 to 10.1.2.0/24 peer 192.168.3.2 \
	tag &quot;ipsec-$domain&quot; tap &quot;enc1&quot;</pre> <h2>OUTGOING NETWORK ADDRESS TRANSLATION</h2>
<p>In some network topologies it is desirable to perform NAT on traffic leaving through the VPN tunnel. In order to achieve that, the <var>src</var> argument is used to negotiate the desired network ID with the peer and the <var>srcnat</var> parameter defines the true local subnet, so that a correct SA can be installed on the local side.</p>
<p>For example, if the local subnet is 192.168.1.0/24 and all the traffic for a specific VPN peer should appear as coming from 10.10.10.1, the following configuration is used:</p> <pre>ikev2 esp from 10.10.10.1 (192.168.1.0/24) to 192.168.2.0/24 \
	peer 10.10.20.1</pre> <p>Naturally, a relevant NAT rule is required in pf.conf(5). For the example above, this would be:</p> <pre>match out on enc0 from 192.168.1.0/24 to 192.168.2.0/24 \
	nat-to 10.10.10.1</pre> <p>From the peer's point of view, the local end of the VPN tunnel is declared to be 10.10.10.1 and all the traffic arrives with that source address.</p> <h2>CRYPTO TRANSFORMS</h2>
<p>The following authentication types are permitted with the <code>auth</code> keyword:</p>
<table> <tr> <td><i>Authentication</i></td> <td><i>Key Length</i></td> <td><i>Truncated Length</i></td> <td><i>Default</i></td> </tr> <tr> <td><code>hmac-md5</code></td> <td>128 bits</td> <td>96 bits</td> <td></td> </tr> <tr> <td><code>hmac-sha1</code></td> <td>160 bits</td> <td>96 bits</td> <td>x</td> </tr> <tr> <td><code>hmac-sha2-256</code></td> <td>256 bits</td> <td>128 bits</td> <td>x</td> </tr> <tr> <td><code>hmac-sha2-384</code></td> <td>384 bits</td> <td>192 bits</td> <td>x</td> </tr> <tr> <td><code>hmac-sha2-512</code></td> <td>512 bits</td> <td>256 bits</td> <td>x</td> </tr>
</table>
<p>The following pseudo-random function types are permitted with the <code>prf</code> keyword:</p>
<table> <tr> <td><i>PRF</i></td> <td><i>Key Length</i></td> <td><i>Default</i></td> <td></td> </tr> <tr> <td><code>hmac-md5</code></td> <td>128 bits</td> <td></td> <td>[IKE only]</td> </tr> <tr> <td><code>hmac-sha1</code></td> <td>160 bits</td> <td>x</td> <td>[IKE only]</td> </tr> <tr> <td><code>hmac-sha2-256</code></td> <td>256 bits</td> <td>x</td> <td>[IKE only]</td> </tr> <tr> <td><code>hmac-sha2-384</code></td> <td>384 bits</td> <td>x</td> <td>[IKE only]</td> </tr> <tr> <td><code>hmac-sha2-512</code></td> <td>512 bits</td> <td>x</td> <td>[IKE only]</td> </tr>
</table>
<p>The following cipher types are permitted with the <code>enc</code> keyword:</p>
<table> <tr> <td><i>Cipher</i></td> <td><i>Key Length</i></td> <td><i>Default</i></td> <td></td> </tr> <tr> <td><code>3des</code></td> <td>168 bits</td> <td>x</td> <td></td> </tr> <tr> <td><code>aes-128</code></td> <td>128 bits</td> <td>x</td> <td></td> </tr> <tr> <td><code>aes-192</code></td> <td>192 bits</td> <td>x</td> <td></td> </tr> <tr> <td><code>aes-256</code></td> <td>256 bits</td> <td>x</td> <td></td> </tr> <tr> <td><code>aes-128-ctr</code></td> <td>160 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>aes-192-ctr</code></td> <td>224 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>aes-256-ctr</code></td> <td>288 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>aes-128-gcm</code></td> <td>160 bits</td> <td>x</td> <td></td> </tr> <tr> <td><code>aes-192-gcm</code></td> <td>224 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>aes-256-gcm</code></td> <td>288 bits</td> <td>x</td> <td></td> </tr> <tr> <td><code>aes-128-gcm-12</code></td> <td>160 bits</td> <td></td> <td>[IKE only]</td> </tr> <tr> <td><code>aes-256-gcm-12</code></td> <td>288 bits</td> <td></td> <td>[IKE only]</td> </tr> <tr> <td><code>blowfish</code></td> <td>160 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>cast</code></td> <td>128 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>chacha20-poly1305</code></td> <td>288 bits</td> <td></td> <td>[ESP only]</td> </tr>
</table>
<p>The following cipher types provide only authentication, not encryption:</p>
<table> <tr> <td><code>aes-128-gmac</code></td> <td>160 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>aes-192-gmac</code></td> <td>224 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>aes-256-gmac</code></td> <td>288 bits</td> <td></td> <td>[ESP only]</td> </tr> <tr> <td><code>null</code></td> <td></td> <td></td> <td>[ESP only]</td> </tr>
</table>
<p>The Extended Sequence Numbers option can be enabled or disabled with the <code>esn</code> or <code>noesn</code> keywords:</p>
<table> <tr> <td><i>ESN</i></td> <td><i>Default</i></td> <td><i></i></td> </tr> <tr> <td><code>esn</code></td> <td>x</td> <td>[ESP only]</td> </tr> <tr> <td><code>noesn</code></td> <td>x</td> <td>[ESP only]</td> </tr>
</table>
<p>Transforms followed by [IKE only] can only be used with the <code>ikesa</code> keyword, transforms with [ESP only] can only be used with the <code>childsa</code> keyword.</p>
<p>Using AES-GMAC or NULL with ESP will only provide authentication. This is useful in setups where AH cannot be used, e.g. when NAT is involved.</p>
<p>The following group types are permitted with the <code>group</code> keyword:</p>
<table> <tr> <td><i>Name</i></td> <td><i>Group</i></td> <td><i>Size</i></td> <td><i>Type</i></td> <td><i>Default</i></td> </tr> <tr> <td><code>modp768</code></td> <td>grp1</td> <td>768</td> <td>MODP</td> <td></td> <td>[insecure]</td> </tr> <tr> <td><code>modp1024</code></td> <td>grp2</td> <td>1024</td> <td>MODP</td> <td>x</td> <td>[weak]</td> </tr> <tr> <td><code>modp1536</code></td> <td>grp5</td> <td>1536</td> <td>MODP</td> <td>x</td> <td>[weak]</td> </tr> <tr> <td><code>modp2048</code></td> <td>grp14</td> <td>2048</td> <td>MODP</td> <td>x</td> </tr> <tr> <td><code>modp3072</code></td> <td>grp15</td> <td>3072</td> <td>MODP</td> <td>x</td> </tr> <tr> <td><code>modp4096</code></td> <td>grp16</td> <td>4096</td> <td>MODP</td> <td>x</td> </tr> <tr> <td><code>modp6144</code></td> <td>grp17</td> <td>6144</td> <td>MODP</td> <td></td> </tr> <tr> <td><code>modp8192</code></td> <td>grp18</td> <td>8192</td> <td>MODP</td> <td></td> </tr> <tr> <td><code>ecp256</code></td> <td>grp19</td> <td>256</td> <td>ECP</td> <td>x</td> </tr> <tr> <td><code>ecp384</code></td> <td>grp20</td> <td>384</td> <td>ECP</td> <td>x</td> </tr> <tr> <td><code>ecp521</code></td> <td>grp21</td> <td>521</td> <td>ECP</td> <td>x</td> </tr> <tr> <td><code>ecp192</code></td> <td>grp25</td> <td>192</td> <td>ECP</td> <td></td> </tr> <tr> <td><code>ecp224</code></td> <td>grp26</td> <td>224</td> <td>ECP</td> <td></td> </tr> <tr> <td><code>brainpool224</code></td> <td>grp27</td> <td>224</td> <td>ECP</td> <td></td> </tr> <tr> <td><code>brainpool256</code></td> <td>grp28</td> <td>256</td> <td>ECP</td> <td></td> </tr> <tr> <td><code>brainpool384</code></td> <td>grp29</td> <td>384</td> <td>ECP</td> <td></td> </tr> <tr> <td><code>brainpool512</code></td> <td>grp30</td> <td>512</td> <td>ECP</td> <td></td> </tr> <tr> <td><code>curve25519</code></td> <td>grp31</td> <td>256</td> <td>Curve25519</td> <td>x</td> </tr> <tr> <td><code>sntrup761x25519</code></td> <td></td> <td>1190 B</td> <td>Hybrid PQKE</td> <td></td> </tr>
</table>
<p>The currently supported group types are either MODP (exponentiation groups modulo a prime), ECP (elliptic curve groups modulo a prime), or Curve25519. MODP groups of less than 2048 bits are considered as weak or insecure (see RFC 8247 section 2.4) and only provided for backwards compatibility.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/iked.conf</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/examples/iked.conf</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The first example is intended for a server with clients connecting to iked(8) as an IPsec gateway, or IKEv2 responder, using mutual public key authentication and additional challenge-based EAP-MSCHAPv2 password authentication:</p> <pre>user &quot;test&quot; &quot;password123&quot;

ikev2 &quot;win7&quot; esp \
	from dynamic to 172.16.2.0/24 \
	peer 10.0.0.0/8 local 192.168.56.0/24 \
	eap &quot;mschap-v2&quot; \
	config address 172.16.2.1 \
	tag &quot;$name-$id&quot;</pre> <p>The next example allows peers to authenticate using a pre-shared key ‘foobar’:</p> <pre>ikev2 &quot;big test&quot; \
	esp proto tcp \
	from 10.0.0.0/8 port 23 to 20.0.0.0/8 port 40 \
	from 192.168.1.1 to 192.168.2.2 \
	peer any local any \
	ikesa \
		enc aes-128-gcm \
		group ecp256 group curve25519 \
	ikesa \
		enc aes-128 auth hmac-sha2-256 \
		group ecp256 group curve25519 \
	childsa enc aes-128-gcm \
	childsa enc aes-128 auth hmac-sha2-256  \
	srcid host.example.com \
	dstid 192.168.0.254 \
	psk &quot;foobar&quot;</pre> <p>The following example illustrates the last matching policy evaluation for incoming connections on an IKEv2 gateway. The peer 192.168.1.34 will always match the first policy because of the <var>quick</var> keyword; connections from the peers 192.168.1.3 and 192.168.1.2 will be matched by one of the last two policies; any other connections from 192.168.1.0/24 will be matched by the ‘subnet’ policy; and any other connection will be matched by the ‘catch all’ policy.</p> <pre>ikev2 quick esp from 10.10.10.0/24 to 10.20.20.0/24 \
	peer 192.168.1.34
ikev2 &quot;catch all&quot; esp from 10.0.1.0/24 to 10.0.2.0/24 \
	peer any
ikev2 &quot;subnet&quot; esp from 10.0.3.0/24 to 10.0.4.0/24 \
	peer 192.168.1.0/24
ikev2 esp from 10.0.5.0/30 to 10.0.5.4/30 peer 192.168.1.2
ikev2 esp from 10.0.5.8/30 to 10.0.5.12/30 peer 192.168.1.3</pre> <p>This example encrypts a <a href="/docs/linux/man/4-gre/">gre</a>(4) tunnel from local machine A (2001:db8::aa:1) to peer D (2001:db8::dd:4) based on FQDN-based public key authentication; <var>transport</var> mode avoids double encapsulation:</p> <pre>ikev2 transport \
	proto gre \
	from 2001:db8::aa:1 to 2001:db8::dd:4 \
	peer D.example.com</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-enc/">enc</a>(4), <a href="/docs/linux/man/4-ipsec/">ipsec</a>(4), <a href="/docs/linux/man/5-ipsec-conf/">ipsec.conf</a>(5), pf.conf(5), ikectl(8), iked(8)</p> <h2>HISTORY</h2>
<p>The <code>iked.conf</code> file format first appeared in OpenBSD 4.8.</p> <h2>AUTHORS</h2>
<p>The iked(8) program was written by Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt;.</p>
