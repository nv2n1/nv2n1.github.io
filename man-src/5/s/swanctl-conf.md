---
title: "swanctl.conf(5)"
name: "swanctl-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swanctl-conf/"
description: "swanctl.conf – swanctl configuration file"
---

<p>swanctl.conf – swanctl configuration file</p> <h2>DESCRIPTION</h2>
<p>swanctl.conf is the configuration file used by the <b>swanctl</b>(8) tool to load configurations and credentials into the strongSwan IKE daemon.</p>
<p>For a description of the basic file syntax, including number/time formats, or how to reference sections or split the configuration in multiple files by including other files, refer to <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5).</p>
 <h2>SETTINGS</h2>
<p>The following settings can be used to configure connections, credentials and pools.</p>
<dl> 
<dt><b>connections</b></dt> 
<dd>Section defining IKE connection configurations. <p>The connections section defines IKE connection configurations, each in its own subsections. In the keyword description below, the connection is named <i>&lt;conn&gt;</i>, but an arbitrary yet unique connection name can be chosen for each connection subsection.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;</b></dt> 
<dd>Section for an IKE connection named &lt;conn&gt;.  </dd> 
<dt><b>connections.&lt;conn&gt;.version</b> [0]</dt> 
<dd>IKE major version to use for connection. <i>1</i> uses IKEv1 aka ISAKMP, <i>2</i> uses IKEv2. A connection using the default of <i>0</i> accepts both IKEv1 and IKEv2 as responder, and initiates the connection actively with IKEv2.  </dd> 
<dt><b>connections.&lt;conn&gt;.local_addrs</b> [%any]</dt> 
<dd>Local address(es) to use for IKE communication, comma separated. Takes single IPv4/IPv6 addresses, DNS names, CIDR subnets or IP address ranges. <p>As initiator, the first non-range/non-subnet is used to initiate the connection from. As responder, the local destination address must match at least to one of the specified addresses, subnets or ranges.</p> <p>If FQDNs are assigned they are resolved every time a configuration lookup is done. If DNS resolution times out, the lookup is delayed for that time.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote_addrs</b> [%any]</dt> 
<dd>Remote address(es) to use for IKE communication, comma separated. Takes single IPv4/IPv6 addresses, DNS names, CIDR subnets or IP address ranges. <p>As initiator, the first non-range/non-subnet is used to initiate the connection to. As responder, the initiator source address must match at least to one of the specified addresses, subnets or ranges.</p> <p>If FQDNs are assigned they are resolved every time a configuration lookup is done. If DNS resolution times out, the lookup is delayed for that time.</p> <p>To initiate a connection, at least one specific address or DNS name must be specified.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local_port</b> [500]</dt> 
<dd>Local UDP port for IKE communication. By default the port of the socket backend is used, which is usually <i>500</i>. If port <i>500</i> is used, automatic IKE port floating to port 4500 is used to work around NAT issues. <p>Using a non-default local IKE port requires support from the socket backend in use (socket-dynamic).</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote_port</b> [500]</dt> 
<dd>Remote UDP port for IKE communication. If the default of port <i>500</i> is used, automatic IKE port floating to port 4500 is used to work around NAT issues.  </dd> 
<dt><b>connections.&lt;conn&gt;.proposals</b> [default]</dt> 
<dd>A proposal is a set of algorithms. For non-AEAD IKE proposals, this includes an encryption algorithm, an integrity algorithm, a pseudo-random function and a key exchange method. For AEAD proposals, instead of encryption and integrity algorithms, a combined mode algorithm is used. <p>With peers that support multiple IKEv2 key exchanges (RFC 9370), up to seven additional key exchanges may be negotiated. They can be configured by prefixing the algorithm keyword with <b>keX_</b> (where X is a number between 1 and 7).</p> <p>For IKEv2, multiple algorithms of the same kind can be specified in a single proposal, from which one gets selected. For IKEv1, only one algorithm per kind is allowed per proposal, more algorithms get implicitly stripped. Use multiple proposals to offer different algorithm combinations with IKEv1.</p> <p>Algorithm keywords get separated using dashes. Multiple proposals may be separated by commas. The special value <i>default</i> forms a default proposal of supported algorithms considered safe, and is usually a good choice for interoperability.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.vips</b> []</dt> 
<dd>Comma separated list of virtual IPs to request in IKEv2 configuration payloads or IKEv1 Mode Config. The wildcard addresses <i>0.0.0.0</i> and <i>::</i> request an arbitrary address, specific addresses may be defined. The responder may return a different address, though, or none at all.  </dd> 
<dt><b>connections.&lt;conn&gt;.aggressive</b> [no]</dt> 
<dd>Enables Aggressive Mode instead of Main Mode with Identity Protection. Aggressive Mode is considered less secure, because the ID and HASH payloads are exchanged unprotected. This allows a passive attacker to snoop peer identities, and even worse, start dictionary attacks on the Preshared Key.  </dd> 
<dt><b>connections.&lt;conn&gt;.pull</b> [yes]</dt> 
<dd>If the default of <i>yes</i> is used, Mode Config works in pull mode, where the initiator actively requests a virtual IP. With <i>no</i>, push mode is used, where the responder pushes down a virtual IP to the initiating peer. <p>Push mode is currently supported for IKEv1, but not in IKEv2. It is used by a few implementations only, pull mode is recommended.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.dscp</b> [000000]</dt> 
<dd>Differentiated Services Field Codepoint to set on outgoing IKE packets for this connection. The value is a six digit binary encoded string specifying the Codepoint to set, as defined in RFC 2474.  </dd> 
<dt><b>connections.&lt;conn&gt;.encap</b> [no]</dt> 
<dd>To enforce UDP encapsulation of ESP packets, the IKE daemon can fake the NAT detection payloads. This makes the peer believe that NAT takes place on the path, forcing it to encapsulate ESP packets in UDP. <p>Usually this is not required, but it can help to work around connectivity issues with too restrictive intermediary firewalls.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.mobike</b> [yes]</dt> 
<dd>Enables MOBIKE on IKEv2 connections. MOBIKE is enabled by default on IKEv2 connections, and allows mobility of clients and multi-homing on servers by migrating active IPsec tunnels. <p>Usually keeping MOBIKE enabled is unproblematic, as it is not used if the peer does not indicate support for it. However, due to the design of MOBIKE, IKEv2 always floats to port 4500 starting from the second exchange. Some implementations don't like this behavior, hence it can be disabled.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.dpd_delay</b> [0s]</dt> 
<dd>Interval to check the liveness of a peer actively using IKEv2 INFORMATIONAL exchanges or IKEv1 R_U_THERE messages. Active DPD checking is only enforced if no IKE or ESP/AH packet has been received for the configured DPD delay.  </dd> 
<dt><b>connections.&lt;conn&gt;.dpd_timeout</b> [0s]</dt> 
<dd>Charon by default uses the normal retransmission mechanism and timeouts to check the liveness of a peer, as all messages are used for liveness checking. For compatibility reasons, with IKEv1 a custom interval may be specified; this option has no effect on connections using IKE2.  </dd> 
<dt><b>connections.&lt;conn&gt;.fragmentation</b> [yes]</dt> 
<dd>Use IKE fragmentation (proprietary IKEv1 extension or RFC 7383 IKEv2 fragmentation). Acceptable values are <i>yes</i> (the default), <i>accept</i>, <i>force</i> and <i>no</i>. If set to <i>yes</i>, and the peer supports it, oversized IKE messages will be sent in fragments. If set to <i>accept</i>, support for fragmentation is announced to the peer but the daemon does not send its own messages in fragments. If set to <i>force</i> (only supported for IKEv1) the initial IKE message will already be fragmented if required. Finally, setting the option to <i>no</i> will disable announcing support for this feature. <p>Note that fragmented IKE messages sent by a peer are always accepted irrespective of the value of this option (even when set to <i>no</i>).</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.childless</b> [allow]</dt> 
<dd>Use childless IKE_SA initiation (RFC 6023) for IKEv2, with the first CHILD_SA created with a separate CREATE_CHILD_SA exchange (e.g. to use an independent key exchange for all CHILD_SAs). Acceptable values are <i>allow</i> (the default), <i>prefer</i>, <i>force</i> and <i>never</i>. If set to <i>allow</i>, responders will accept childless IKE_SAs (as indicated via notify in the IKE_SA_INIT response) while initiators continue to create regular IKE_SAs with the first CHILD_SA created during IKE_AUTH, unless the IKE_SA is initiated explicitly without any children (which will fail if the responder does not support or has disabled this extension). The effect of <i>prefer</i> is the same as <i>allow</i> on responders, but as initiator a childless IKE_SA is initiated if the responder supports it. If set to <i>force</i>, only childless initiation is accepted in either role. Finally, setting the option to <i>never</i> disables support for childless IKE_SAs as responder.  </dd> 
<dt><b>connections.&lt;conn&gt;.send_certreq</b> [yes]</dt> 
<dd>Send certificate request payloads to offer trusted root CA certificates to the peer. Certificate requests help the peer to choose an appropriate certificate/private key for authentication and are enabled by default. <p>Disabling certificate requests can be useful if too many trusted root CA certificates are installed, as each certificate request increases the size of the initial IKE packets.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.send_cert</b> [ifasked]</dt> 
<dd>Send certificate payloads when using certificate authentication. With the default of <i>ifasked</i> the daemon sends certificate payloads only if certificate requests have been received. <i>never</i> disables sending of certificate payloads altogether, <i>always</i> causes certificate payloads to be sent unconditionally whenever certificate authentication is used.  </dd> 
<dt><b>connections.&lt;conn&gt;.ocsp</b> [reply]</dt> 
<dd>Send OCSP status requests in certificate request payloads and/or send OCSP status response in certificate payloads when using certificate authentication. With the default of <i>reply</i> the daemon sends OCSP status responses in certificate payloads if an OCSP status request has been received in a certificate request, <i>never</i> disables sending of OCSP status requests and responses altogether, <i>request</i> causes OCSP status requests in certificate request payloads to be sent whenever certificate authentication is used, <i>both</i> combines <i>reply</i> and <i>request</i>.   </dd> 
<dt><b>connections.&lt;conn&gt;.ppk_id</b> []</dt> 
<dd>String identifying the Postquantum Preshared Key (PPK) to be used.  </dd> 
<dt><b>connections.&lt;conn&gt;.ppk_required</b> [no]</dt> 
<dd>Whether a Postquantum Preshared Key (PPK) is required for this connection.  </dd> 
<dt><b>connections.&lt;conn&gt;.keyingtries</b> [1]</dt> 
<dd>Number of retransmission sequences to perform during initial connect. Instead of giving up initiation after the first retransmission sequence with the default value of <i>1</i>, additional sequences may be started according to the configured value. A value of <i>0</i> initiates a new sequence until the connection establishes or fails with a permanent error.  </dd> 
<dt><b>connections.&lt;conn&gt;.unique</b> [no]</dt> 
<dd>Connection uniqueness policy to enforce. To avoid multiple connections from the same user, a uniqueness policy can be enforced. The value <i>never</i> does never enforce such a policy, even if a peer included INITIAL_CONTACT notification messages, whereas <i>no</i> replaces existing connections for the same identity if a new one has the INITIAL_CONTACT notify. <i>keep</i> rejects new connection attempts if the same user already has an active connection, <i>replace</i> deletes any existing connection if a new one for the same user gets established. <p>To compare connections for uniqueness, the remote IKE identity is used. If EAP or XAuth authentication is involved, the EAP-Identity or XAuth username is used to enforce the uniqueness policy instead.</p> <p>On initiators this setting specifies whether an INITIAL_CONTACT notify is sent during IKE_AUTH if no existing connection is found with the remote peer (determined by the identities of the first authentication round). Unless set to <i>never</i> the client will send a notify.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.reauth_time</b> [0s]</dt> 
<dd>Time to schedule IKE reauthentication. IKE reauthentication recreates the IKE/ISAKMP SA from scratch and re-evaluates the credentials. In asymmetric configurations (with EAP or configuration payloads) it might not be possible to actively reauthenticate as responder. The IKEv2 reauthentication lifetime negotiation can instruct the client to perform reauthentication. <p>Reauthentication is disabled by default. Enabling it can usually result in short connection interruptions, even when using make-before-break reauthentication, which is now the default. However, they are significantly shorter than when using the legacy break-before-make approach.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.rekey_time</b> [4h]</dt> 
<dd>IKE rekeying refreshes key material using a Diffie-Hellman exchange, but does not re-check associated credentials. It is supported in IKEv2 only, IKEv1 performs a reauthentication procedure instead. <p>With the default value IKE rekeying is scheduled every 4 hours, minus the configured <b>rand_time</b>. If a <b>reauth_time</b> is configured, <b>rekey_time</b> defaults to zero disabling rekeying; explicitly set both to enforce rekeying and reauthentication.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.over_time</b> [10% of rekey_time/reauth_time]</dt> 
<dd>Hard IKE_SA lifetime if rekey/reauth does not complete, as time. To avoid having an IKE/ISAKMP kept alive if IKE reauthentication or rekeying fails perpetually, a maximum hard lifetime may be specified. If the IKE_SA fails to rekey or reauthenticate within the specified time, the IKE_SA gets closed. <p>In contrast to CHILD_SA rekeying, <b>over_time</b> is relative in time to the <b>rekey_time</b> <i>and</i> <b>reauth_time</b> values, as it applies to both.</p> <p>The default is 10% of the longer of <b>rekey_time</b> and <b>reauth_time</b>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.rand_time</b> [over_time]</dt> 
<dd>Time range from which to choose a random value to subtract from rekey/reauth times. To avoid having both peers initiating the rekey/reauth procedure simultaneously, a random time gets subtracted from the rekey/reauth times. <p>The default is equal to the configured <b>over_time</b>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.pools</b> []</dt> 
<dd>Comma separated list of named IP pools to allocate virtual IP addresses and other configuration attributes from. Each name references a pool by name from either the <b>pools</b> section or an external pool.  </dd> 
<dt><b>connections.&lt;conn&gt;.if_id_in</b> [0]</dt> 
<dd>XFRM interface ID set on inbound policies/SA, can be overridden by child config, see there for details. <p>The special value <i>%unique</i> allocates a unique interface ID per IKE_SA, which is inherited by all its CHILD_SAs (unless overridden there), beyond that the value <i>%unique-dir</i> assigns a different unique interface ID for each direction (in/out).</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.if_id_out</b> [0]</dt> 
<dd>XFRM interface ID set on outbound policies/SA, can be overridden by child config, see there for details. <p>The special value <i>%unique</i> allocates a unique interface ID per IKE_SA, which is inherited by all its CHILD_SAs (unless overridden there), beyond that the value <i>%unique-dir</i> assigns a different unique interface ID for each direction (in/out).</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.mediation</b> [no]</dt> 
<dd>Whether this connection is a mediation connection, that is, whether this connection is used to mediate other connections using the IKEv2 Mediation Extension. Mediation connections create no CHILD_SA.  </dd> 
<dt><b>connections.&lt;conn&gt;.mediated_by</b> []</dt> 
<dd>The name of the connection to mediate this connection through. If given, the connection will be mediated through the named mediation connection. The mediation connection must have <b>mediation</b> enabled.  </dd> 
<dt><b>connections.&lt;conn&gt;.mediation_peer</b> []</dt> 
<dd>Identity under which the peer is registered at the mediation server, that is, the IKE identity the other end of this connection uses as its local identity on its connection to the mediation server. This is the identity we request the mediation server to mediate us with. Only relevant on connections that set <b>mediated_by</b>. If it is not given, the remote IKE identity of the first authentication round of this connection will be used.  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;</b></dt> 
<dd>Section for a local authentication round. A local authentication round defines the rules how authentication is performed for the local peer. Multiple rounds may be defined to use IKEv2 RFC 4739 Multiple Authentication or IKEv1 XAuth. <p>Each round is defined in a section having <i>local</i> as prefix, and an optional unique suffix. To define a single authentication round, the suffix may be omitted.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.round</b> [0]</dt> 
<dd>Optional numeric identifier by which authentication rounds are sorted. If not specified rounds are ordered by their position in the config file/VICI message.  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.certs</b> []</dt> 
<dd>Comma separated list of certificate candidates to use for authentication. The certificates may use a relative path from the <b>swanctl</b> <i>x509</i> directory or an absolute path. <p>The certificate used for authentication is selected based on the received certificate request payloads. If no appropriate CA can be located, the first certificate is used.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.cert&lt;suffix&gt;</b> []</dt> 
<dd>Section for a certificate candidate to use for authentication. Certificates in <i>certs</i> are transmitted as binary blobs, these sections offer more flexibility.  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.cert&lt;suffix&gt;.file</b> []</dt> 
<dd>Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. <p>Configure either this or <i>handle</i>, but not both, in one section.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.cert&lt;suffix&gt;.handle</b> []</dt> 
<dd>Hex-encoded CKA_ID of the certificate on a token. <p>Configure either this or <i>file</i>, but not both, in one section.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.cert&lt;suffix&gt;.slot</b> []</dt> 
<dd>Optional slot number of the token that stores the certificate.  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.cert&lt;suffix&gt;.module</b> []</dt> 
<dd>Optional PKCS#11 module name.  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.pubkeys</b> []</dt> 
<dd>Comma separated list of raw public key candidates to use for authentication. The public keys may use a relative path from the <b>swanctl</b> <i>pubkey</i> directory or an absolute path. <p>Even though multiple local public keys could be defined in principle, only the first public key in the list is used for authentication.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.auth</b> [pubkey]</dt> 
<dd>Authentication to perform locally. <i>pubkey</i> uses public key authentication using a private key associated to a usable certificate. <i>psk</i> uses pre-shared key authentication. The IKEv1 specific <i>xauth</i> is used for XAuth or Hybrid authentication, while the IKEv2 specific <i>eap</i> keyword defines EAP authentication. <p>For <i>xauth</i>, a specific backend name may be appended, separated by a dash. The appropriate <i>xauth</i> backend is selected to perform the XAuth exchange. For traditional XAuth, the <i>xauth</i> method is usually defined in the second authentication round following an initial <i>pubkey</i> (or <i>psk</i>) round. Using <i>xauth</i> in the first round performs Hybrid Mode client authentication.</p> <p>For <i>eap</i>, a specific EAP method name may be appended, separated by a dash. An EAP module implementing the appropriate method is selected to perform the EAP conversation.</p> <p>If both peers support RFC 7427 (&quot;Signature Authentication in IKEv2&quot;) specific hash algorithms to be used during IKEv2 authentication may be configured. To do so use <i>ike:</i> followed by a trust chain signature scheme constraint (see description of the <b>remote</b> section's <b>auth</b> keyword). For example, with <i>ike:pubkey-sha384-sha256</i> a public key signature scheme with either SHA-384 or SHA-256 would get used for authentication, in that order and depending on the hash algorithms supported by the peer. If no specific hash algorithms are configured, the default is to prefer an algorithm that matches or exceeds the strength of the signature key. If no constraints with <i>ike:</i> prefix are configured any signature scheme constraint (without <i>ike:</i> prefix) will also apply to IKEv2 authentication, unless this is disabled in <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5). To use RSASSA-PSS signatures use <i>rsa/pss</i> instead of <i>pubkey</i> or <i>rsa</i> as in e.g. <i>ike:rsa/pss-sha256</i>. If <i>pubkey</i> or <i>rsa</i> constraints are configured RSASSA-PSS signatures will only be used if enabled in <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5).</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.id</b> []</dt> 
<dd>IKE identity to use for authentication round. When using certificate authentication, the IKE identity must be contained in the certificate, either as subject or as subjectAltName. <p>The identity can be an IP address, a fully-qualified domain name, an email address or a Distinguished Name for which the ID type is determined automatically and the string is converted to the appropriate encoding. To enforce a specific identity type, a prefix may be used, followed by a colon (:). If the number sign (#) follows the colon, the remaining data is interpreted as hex encoding, otherwise the string is used as-is as the identification data. Note that this implies that no conversion is performed for non-string identities. For example, <i>ipv4:10.0.0.1</i> does not create a valid ID_IPV4_ADDR IKE identity, as it does not get converted to binary 0x0a000001. Instead, one could use <i>ipv4:#0a000001</i> to get a valid identity, but just using the implicit type with automatic conversion is usually simpler. The same applies to the ASN1 encoded types. The following prefixes are known: <i>ipv4</i>, <i>ipv6</i>, <i>rfc822</i>, <i>email</i>, <i>userfqdn</i>, <i>fqdn</i>, <i>dns</i>, <i>asn1dn</i>, <i>asn1gn</i> and <i>keyid</i>. Custom type prefixes may be specified by surrounding the numerical type value by curly brackets.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.eap_id</b> [id]</dt> 
<dd>Client EAP-Identity to use in EAP-Identity exchange and the EAP method.  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.aaa_id</b> [remote-id]</dt> 
<dd>Server side EAP-Identity to expect in the EAP method. Some EAP methods, such as EAP-TLS, use an identity for the server to perform mutual authentication. This identity may differ from the IKE identity, especially when EAP authentication is delegated from the IKE responder to an AAA backend. <p>For EAP-(T)TLS, this defines the identity for which the server must provide a certificate in the TLS exchange.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.local&lt;suffix&gt;.xauth_id</b> [id]</dt> 
<dd>Client XAuth username used in the XAuth exchange.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;</b></dt> 
<dd>Section for a remote authentication round. A remote authentication round defines the constraints how the peers must authenticate to use this connection. Multiple rounds may be defined to use IKEv2 RFC 4739 Multiple Authentication or IKEv1 XAuth. <p>Each round is defined in a section having <i>remote</i> as prefix, and an optional unique suffix. To define a single authentication round, the suffix may be omitted.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.round</b> [0]</dt> 
<dd>Optional numeric identifier by which authentication rounds are sorted. If not specified rounds are ordered by their position in the config file/VICI message.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.id</b> [%any]</dt> 
<dd>IKE identity to expect for authentication round. Refer to the <b>local</b> section's <b>id</b> keyword for details. <p>It's possible to use wildcards to match remote identities (e.g. <i>*@strongswan.org</i>, <i>*.strongswan.org</i>, or <i>C=CH,O=strongSwan,CN=*</i>). Connections with exact matches are preferred. When using distinguished names with wildcards, the <i>charon.rdn_matching</i> option in <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5) specifies how RDNs are matched.</p> <p>Extended POSIX regular expressions are also supported for remote identity matching. They must start with an explicit type prefix, followed by a caret character ('^'), and end with a dollar sign ('$') to indicate an anchored pattern. Make sure to escape backslash characters when configuring identities in double quotes. Supported types are <i>rfc822</i>, <i>email</i>, <i>userfqdn</i>, <i>fqdn</i>, <i>dns</i>, and <i>asn1dn</i>. While regular expressions are always matched against the string representation of other identities, the type must match as well. The matching is performed case insensitive. Examples: <i>email:^(moon|sun)@strongswan\.org$</i>, <i>fqdn:^vpn[0-9]+\.strongswan\.org$</i>, <i>&quot;asn1dn:^.*CN=.+\\.strongswan\\.org$&quot;</i>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.eap_id</b> [id]</dt> 
<dd>Use EAP-Identity method to request an identity from the client to match against and use during EAP authentication. There is currently no &quot;best&quot; match, configs are matched in the order they are loaded. <p>Wildcards and regular expressions are supported, refer to the <b>id</b> keyword for details.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.groups</b> []</dt> 
<dd>Comma separated authorization group memberships to require. The peer must prove membership to at least one of the specified groups. Group membership can be certified by different means, for example by appropriate Attribute Certificates or by an AAA backend involved in the authentication.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cert_policy</b> []</dt> 
<dd>Comma separated list of certificate policy OIDs the peer's certificate must have. OIDs are specified using the numerical dotted representation.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.certs</b> []</dt> 
<dd>Comma separated list of certificates to accept for authentication. The certificates may use a relative path from the <b>swanctl</b> <i>x509</i> directory or an absolute path.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cert&lt;suffix&gt;</b> []</dt> 
<dd>Section for a certificate to accept for authentication. Certificates in <i>certs</i> are transmitted as binary blobs, these sections offer more flexibility.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cert&lt;suffix&gt;.file</b> []</dt> 
<dd>Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. <p>Configure either this or <i>handle</i>, but not both, in one section.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cert&lt;suffix&gt;.handle</b> []</dt> 
<dd>Hex-encoded CKA_ID of the certificate on a token. <p>Configure either this or <i>file</i>, but not both, in one section.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cert&lt;suffix&gt;.slot</b> []</dt> 
<dd>Optional slot number of the token that stores the certificate.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cert&lt;suffix&gt;.module</b> []</dt> 
<dd>Optional PKCS#11 module name.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cacerts</b> []</dt> 
<dd>Comma separated list of CA certificates to accept for authentication. The certificates may use a relative path from the <b>swanctl</b> <i>x509ca</i> directory or an absolute path.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cacert&lt;suffix&gt;</b> []</dt> 
<dd>Section for a CA certificate to accept for authentication. Certificates in <i>cacerts</i> are transmitted as binary blobs, these sections offer more flexibility.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cacert&lt;suffix&gt;.file</b> []</dt> 
<dd>Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. <p>Configure either this or <i>handle</i>, but not both, in one section.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cacert&lt;suffix&gt;.handle</b> []</dt> 
<dd>Hex-encoded CKA_ID of the CA certificate on a token. <p>Configure either this or <i>file</i>, but not both, in one section.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cacert&lt;suffix&gt;.slot</b> []</dt> 
<dd>Optional slot number of the token that stores the CA certificate.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.cacert&lt;suffix&gt;.module</b> []</dt> 
<dd>Optional PKCS#11 module name.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.ca_id</b> []</dt> 
<dd>The specified identity must be contained in one (intermediate) CA of the remote peer trustchain, either as subject or as subjectAltName. This has the same effect as specifying <i>cacerts</i> to force clients under a CA to specific connections; it does not require the CA certificate to be available locally, and can be received from the peer during the IKE exchange.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.pubkeys</b> []</dt> 
<dd>Comma separated list of raw public keys to accept for authentication. The public keys may use a relative path from the <b>swanctl</b> <i>pubkey</i> directory or an absolute path.  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.revocation</b> [relaxed]</dt> 
<dd>Certificate revocation policy for CRL or OCSP revocation. <p>A <i>strict</i> revocation policy fails if no revocation information is available, i.e. the certificate is not known to be unrevoked.</p> <p><i>ifuri</i> fails only if a CRL/OCSP URI is available, but certificate revocation checking fails, i.e. there should be revocation information available, but it could not be obtained.</p> <p>The default revocation policy <i>relaxed</i> fails only if a certificate is revoked, i.e. it is explicitly known that it is bad.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.remote&lt;suffix&gt;.auth</b> [pubkey]</dt> 
<dd>Authentication to expect from remote. See the <b>local</b> section's <b>auth</b> keyword description about the details of supported mechanisms. <p>To require a trustchain public key strength for the remote side, specify the key type followed by the minimum strength in bits (for example <i>ecdsa-384</i> or <i>rsa-2048-ecdsa-256</i>). To limit the acceptable set of hashing algorithms for trustchain validation, append hash algorithms to <i>pubkey</i> or a key strength definition (for example <i>pubkey-sha256-sha512</i>, <i>rsa-2048-sha256-sha384-sha512</i> or <i>rsa-2048-sha256-ecdsa-256-sha256-sha384</i>). Unless disabled in <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5), or explicit IKEv2 signature constraints are configured (refer to the description of the <b>local</b> section's <b>auth</b> keyword for details), such key types and hash algorithms are also applied as constraints against IKEv2 signature authentication schemes used by the remote side. To require RSASSA-PSS signatures use <i>rsa/pss</i> instead of <i>pubkey</i> or <i>rsa</i> as in e.g. <i>rsa/pss-sha256</i>. If <i>pubkey</i> or <i>rsa</i> constraints are configured RSASSA-PSS signatures will only be accepted if enabled in <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5).</p>  <p>To specify trust chain constraints for EAP-(T)TLS, append a colon to the EAP method, followed by the key type/size and hash algorithm as discussed above (e.g. <i>eap-tls:ecdsa-384-sha384</i>).</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;</b></dt> 
<dd>CHILD_SA configuration sub-section. Each connection definition may have one or more sections in its <i>children</i> subsection. The section name defines the name of the CHILD_SA configuration, which must be unique within the connection.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.ah_proposals</b> []</dt> 
<dd>AH proposals to offer for the CHILD_SA. A proposal is a set of algorithms. For AH, this includes an integrity algorithm and an optional key exchange method. If a KE method is specified, CHILD_SA/Quick Mode rekeying and initial negotiation uses a separate key exchange using the negotiated method (refer to <i>esp_proposals</i> for details). <p>With peers that support multiple IKEv2 key exchanges (RFC 9370), up to seven additional key exchanges may be negotiated. They can be configured by prefixing the algorithm keyword with <b>keX_</b> (where X is a number between 1 and 7).</p> <p>For IKEv2, multiple algorithms of the same kind can be specified in a single proposal, from which one gets selected. For IKEv1, only one algorithm per kind is allowed per proposal, more algorithms get implicitly stripped. Use multiple proposals to offer different algorithm combinations with IKEv1.</p> <p>Algorithm keywords get separated using dashes. Multiple proposals may be separated by commas. The special value <i>default</i> forms a default proposal of supported algorithms considered safe, and is usually a good choice for interoperability. By default no AH proposals are included, instead ESP is proposed.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.esp_proposals</b> [default]</dt> 
<dd>ESP proposals to offer for the CHILD_SA. A proposal is a set of algorithms. For non-AEAD ESP proposals, this includes an integrity algorithm, an encryption algorithm, an optional key exchange method and an optional Extended Sequence Number Mode indicator. For AEAD proposals, a combined mode algorithm is used instead of the separate encryption/integrity algorithms. <p>If a key exchange method is negotiated, CHILD_SA/Quick Mode rekeying and initial negotiation use a separate key exchange using the specified method. However, for IKEv2, the keys of the CHILD_SA created implicitly with the IKE_SA will always be derived from the IKE_SA's key material. So any key exchange method specified here will only apply when the CHILD_SA is later rekeyed or is created with a separate CREATE_CHILD_SA exchange. A proposal mismatch might, therefore, not immediately be noticed when the SA is established, but may later cause rekeying to fail. If one or more key exchange methods are configured in a proposal, the key exchange can be made optional by also adding <b>none</b>.</p>  <p>With peers that support multiple IKEv2 key exchanges (RFC 9370), up to seven additional key exchanges may be negotiated. They can be configured by prefixing the algorithm keyword with <b>keX_</b> (where X is a number between 1 and 7). Additional key exchanges can be made optional by adding <b>keX_none</b> to a proposal.</p> <p>Extended Sequence Number support may be indicated with the <i>esn</i> and <i>noesn</i> values, both may be included to indicate support for both modes. If omitted, <i>noesn</i> is assumed.</p> <p>For IKEv2, multiple algorithms of the same kind can be specified in a single proposal, from which one gets selected. For IKEv1, only one algorithm per kind is allowed per proposal, more algorithms get implicitly stripped. Use multiple proposals to offer different algorithm combinations with IKEv1.</p> <p>Algorithm keywords get separated using dashes. Multiple proposals may be separated by commas. The special value <i>default</i> forms a default proposal of supported algorithms considered safe, and is usually a good choice for interoperability. If no algorithms are specified for AH nor ESP, the <i>default</i> set of algorithms for ESP is included.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.sha256_96</b> [no]</dt> 
<dd>HMAC-SHA-256 is used with 128-bit truncation with IPsec. For compatibility with implementations that incorrectly use 96-bit truncation this option may be enabled to configure the shorter truncation length in the kernel. This is not negotiated, so this only works with peers that use the incorrect truncation length (or have this option enabled).  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.local_ts</b> [dynamic]</dt> 
<dd>Comma separated list of local traffic selectors to include in CHILD_SA. Each selector is a CIDR subnet definition, followed by an optional proto/port selector. The special value <i>dynamic</i> may be used instead of a subnet definition, which gets replaced by the tunnel outer address or the virtual IP, if negotiated. This is the default. <p>A protocol/port selector is surrounded by opening and closing square brackets. Between these brackets, a numeric or <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3) protocol name may be specified. After the optional protocol restriction, an optional port restriction may be specified, separated by a slash. The port restriction may be numeric, a <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3) service name, or the special value <i>opaque</i> for RFC 4301 OPAQUE selectors. Port ranges may be specified as well, none of the kernel backends currently support port ranges, though. If the protocol is <i>icmp</i> or <i>ipv6-icmp</i>, the port is interpreted as ICMP message type if it is less than 256 or as type and code if it is greater or equal to 256, with the type in the most significant 8 bits and the code in the least significant 8 bits.</p> <p>When IKEv1 is used only the first selector is interpreted, except if the Cisco Unity extension plugin is used. This is due to a limitation of the IKEv1 protocol, which only allows a single pair of selectors per CHILD_SA. So to tunnel traffic matched by several pairs of selectors when using IKEv1 several children (CHILD_SAs) have to be defined that cover the selectors.</p> <p>The IKE daemon uses traffic selector narrowing for IKEv1, the same way it is standardized and implemented for IKEv2. However, this may lead to problems with other implementations. To avoid that, configure identical selectors in such scenarios.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.remote_ts</b> [dynamic]</dt> 
<dd>Comma separated list of remote selectors to include in CHILD_SA. See <b>local_ts</b> for a description of the selector syntax.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.rekey_time</b> [1h or life_time - 10%]</dt> 
<dd>Time to schedule CHILD_SA rekeying. CHILD_SA rekeying refreshes key material, optionally using a Diffie-Hellman exchange if a group is specified in the proposal. <p>To avoid rekey collisions initiated by both ends simultaneously, a value in the range of <b>rand_time</b> gets subtracted to form the effective soft lifetime.</p> <p>If <b>life_time</b> is explicitly configured, <b>rekey_time</b> defaults to 10% less than that, otherwise, CHILD_SA rekeying is scheduled every hour, minus <b>rand_time</b>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.life_time</b> [rekey_time + 10%]</dt> 
<dd>Maximum lifetime before CHILD_SA gets closed. Usually this hard lifetime is never reached, because the CHILD_SA gets rekeyed before. If that fails for whatever reason, this limit closes the CHILD_SA. <p>The default is 10% more than the <b>rekey_time</b>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.rand_time</b> [life_time - rekey_time]</dt> 
<dd>Time range from which to choose a random value to subtract from <b>rekey_time</b>. The default is the difference between <b>life_time</b> and <b>rekey_time</b>.   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.rekey_bytes</b> [0 or life_bytes - 10%]</dt> 
<dd>Number of bytes processed before initiating CHILD_SA rekeying. CHILD_SA rekeying refreshes key material, optionally using a Diffie-Hellman exchange if a group is specified in the proposal. <p>To avoid rekey collisions initiated by both ends simultaneously, a value in the range of <b>rand_bytes</b> gets subtracted to form the effective soft volume limit.</p> <p>Volume based CHILD_SA rekeying is disabled by default. If <b>life_bytes</b> is explicitly configured, <b>rekey_bytes</b> defaults to 10% less than that.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.life_bytes</b> [rekey_bytes + 10%]</dt> 
<dd>Maximum bytes processed before CHILD_SA gets closed. Usually this hard volume limit is never reached, because the CHILD_SA gets rekeyed before. If that fails for whatever reason, this limit closes the CHILD_SA. <p>The default is 10% more than <b>rekey_bytes</b>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.rand_bytes</b> [life_bytes - rekey_bytes]</dt> 
<dd>Byte range from which to choose a random value to subtract from <b>rekey_bytes</b>. The default is the difference between <b>life_bytes</b> and <b>rekey_bytes</b>.   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.rekey_packets</b> [0 or life_packets - 10%]</dt> 
<dd>Number of packets processed before initiating CHILD_SA rekeying. CHILD_SA rekeying refreshes key material, optionally using a Diffie-Hellman exchange if a group is specified in the proposal. <p>To avoid rekey collisions initiated by both ends simultaneously, a value in the range of <b>rand_packets</b> gets subtracted to form the effective soft packet count limit.</p> <p>Packet count based CHILD_SA rekeying is disabled by default. If <b>life_packets</b> is explicitly configured, <b>rekey_packets</b> defaults to 10% less than that.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.life_packets</b> [rekey_packets + 10%]</dt> 
<dd>Maximum number of packets processed before CHILD_SA gets closed. Usually this hard packets limit is never reached, because the CHILD_SA gets rekeyed before. If that fails for whatever reason, this limit closes the CHILD_SA. <p>The default is 10% more than <b>rekey_bytes</b>.</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.rand_packets</b> [life_packets - rekey_packets]</dt> 
<dd>Packet range from which to choose a random value to subtract from <b>rekey_packets</b>. The default is the difference between <b>life_packets</b> and <b>rekey_packets</b>.   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.updown</b> []</dt> 
<dd>Updown script to invoke on CHILD_SA up and down events.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.hostaccess</b> [no]</dt> 
<dd>Hostaccess variable to pass to <b>updown</b> script.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.mode</b> [tunnel]</dt> 
<dd>IPsec Mode to establish CHILD_SA with. <i>tunnel</i> negotiates the CHILD_SA in IPsec Tunnel Mode, whereas <i>transport</i> uses IPsec Transport Mode. <i>transport_proxy</i> signifying the special Mobile IPv6 Transport Proxy Mode. <i>iptfs</i> is IP-TFS tunnel mode with aggregation and fragmentation. <i>beet</i> is the Bound End to End Tunnel mixture mode, working with fixed inner addresses without the need to include them in each packet. <p>The <i>transport</i>, <i>iptfs</i> and <i>beet</i> modes are subject to mode negotiation; <i>tunnel</i> mode is negotiated if the preferred mode is not available.</p> <p><i>pass</i> and <i>drop</i> are used to install shunt policies which explicitly bypass the defined traffic from IPsec processing or drop it, respectively.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.policies</b> [yes]</dt> 
<dd>Whether to install IPsec policies or not. Disabling this can be useful in some scenarios e.g. MIPv6, where policies are not managed by the IKE daemon.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.policies_fwd_out</b> [no]</dt> 
<dd>Whether to install outbound FWD IPsec policies or not. Enabling this is required in case there is a drop policy that would match and block forwarded traffic for this CHILD_SA.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.dpd_action</b> [clear]</dt> 
<dd>Action to perform for this CHILD_SA on DPD timeout. The default <i>clear</i> closes the CHILD_SA and does not take further action. <i>trap</i> installs a trap policy, which will catch matching traffic and tries to re-negotiate the tunnel on-demand (note that this is redundant if <b>start_action</b> includes <i>trap</i>). <i>restart</i> immediately tries to re-negotiate the CHILD_SA under a fresh IKE_SA.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.ipcomp</b> [no]</dt> 
<dd>Enable IPComp compression before encryption. If enabled, IKE tries to negotiate IPComp compression to compress ESP payload data prior to encryption.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.inactivity</b> [0s]</dt> 
<dd>Timeout before closing CHILD_SA after inactivity. If no traffic has been processed in either direction for the configured timeout, the CHILD_SA gets closed due to inactivity. The default value of <i>0</i> disables inactivity checks.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.reqid</b> [0]</dt> 
<dd>Fixed reqid to use for this CHILD_SA. This might be helpful in some scenarios, but works only if each CHILD_SA configuration is instantiated not more than once. The default of <i>0</i> uses dynamic reqids, allocated incrementally.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.priority</b> [0]</dt> 
<dd>Optional fixed priority for IPsec policies. This could be useful to install high-priority drop policies. The default of <i>0</i> uses dynamically calculated priorities based on the size of the traffic selectors.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.interface</b> []</dt> 
<dd>Optional interface name to restrict IPsec policies.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.mark_in</b> [0/0x00000000]</dt> 
<dd>Netfilter mark and mask for input traffic. On Linux, Netfilter may require marks on each packet to match an SA/policy having that option set. This allows installing duplicate policies and enables Netfilter rules to select specific SAs/policies for incoming traffic. Note that inbound marks are only set on policies, by default, unless *mark_in_sa* is enabled. The special value <i>%unique</i> sets a unique mark on each CHILD_SA instance, beyond that the value <i>%unique-dir</i> assigns a different unique mark for each CHILD_SA direction (in/out). <p>An additional mask may be appended to the mark, separated by <i>/</i>. The default mask if omitted is 0xffffffff.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.mark_in_sa</b> [no]</dt> 
<dd>Whether to set *mark_in* on the inbound SA. By default, the inbound mark is only set on the inbound policy. The tuple destination address, protocol and SPI is unique and the mark is not required to find the correct SA, allowing to mark traffic after decryption instead (where more specific selectors may be used) to match different policies. Marking packets before decryption is still possible, even if no mark is set on the SA.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.mark_out</b> [0/0x00000000]</dt> 
<dd>Netfilter mark and mask for output traffic. On Linux, Netfilter may require marks on each packet to match a policy/SA having that option set. This allows installing duplicate policies and enables Netfilter rules to select specific policies/SAs for outgoing traffic. The special value <i>%unique</i> sets a unique mark on each CHILD_SA instance, beyond that the value <i>%unique-dir</i> assigns a different unique mark for each CHILD_SA direction (in/out). <p>An additional mask may be appended to the mark, separated by <i>/</i>. The default mask if omitted is 0xffffffff.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.set_mark_in</b> [0/0x00000000]</dt> 
<dd>Netfilter mark applied to packets after the inbound IPsec SA processed them. This way it's not necessary to mark packets via Netfilter before decryption or right afterwards to match policies or process them differently (e.g. via policy routing). <p>An additional mask may be appended to the mark, separated by <i>/</i>. The default mask if omitted is 0xffffffff. The special value <i>%same</i> uses the value (but not the mask) from <b>mark_in</b> as mark value, which can be fixed, <i>%unique</i> or <i>%unique-dir</i>.</p>  <p>Setting marks in XFRM input requires Linux 4.19 or higher.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.set_mark_out</b> [0/0x00000000]</dt> 
<dd>Netfilter mark applied to packets after the outbound IPsec SA processed them. This allows processing ESP packets differently than the original traffic (e.g. via policy routing). <p>An additional mask may be appended to the mark, separated by <i>/</i>. The default mask if omitted is 0xffffffff. The special value <i>%same</i> uses the value (but not the mask) from <b>mark_out</b> as mark value, which can be fixed, <i>%unique</i> or <i>%unique-dir</i>.</p>  <p>Setting marks in XFRM output is supported since Linux 4.14. Setting a mask requires at least Linux 4.19.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.if_id_in</b> [0]</dt> 
<dd>XFRM interface ID set on inbound policies/SA. This allows installing duplicate policies/SAs and associates them with an interface with the same ID. The special value <i>%unique</i> sets a unique interface ID on each CHILD_SA instance, beyond that the value <i>%unique-dir</i> assigns a different unique interface ID for each CHILD_SA direction (in/out).  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.if_id_out</b> [0]</dt> 
<dd>XFRM interface ID set on outbound policies/SA. This allows installing duplicate policies/SAs and associates them with an interface with the same ID. The special value <i>%unique</i> sets a unique interface ID on each CHILD_SA instance, beyond that the value <i>%unique-dir</i> assigns a different unique interface ID for each CHILD_SA direction (in/out). <p>The daemon will not install routes for CHILD_SAs that have this option set.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.label</b> []</dt> 
<dd>Optional security label (e.g. SELinux context), IKEv2 only. Refer to <b>label_mode</b> for details on how labels are processed.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.label_mode</b> [system]</dt> 
<dd>Defines the mode in which the configured security label is used. The default value of <i>system</i> selects <i>selinux</i> if strongSwan was built with SELinux support and SELinux is enabled by the kernel, otherwise, <i>simple</i> will be selected. <p>If set to <i>simple</i>, the label will be used as is as an additional identifier/selector on the IKEv2 level when negotiating CHILD_SAs and selecting configs, labels are not installed in the kernel and received labels have to match exactly.</p> <p>If set to <i>selinux</i>, which is only allowed if SELinux is usable on the system, the configured label is expected to be a generic context (e.g. <i>system_u:object_r:ipsec_spd_t:s0</i>) for which flows, whose context match it via association:polmatch, will trigger an acquire if no SA exists yet for the flow's specific context. The configured label is installed on (trap) policies, so this should generally be combined with <i>trap</i> in <b>start_action</b>. However, if the connection is initiated directly, without acquire, a childless IKE_SA is established and appropriate trap policies are installed on both ends. Labels received from peers are accepted if they match the configured label via association:polmatch.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.tfc_padding</b> [0]</dt> 
<dd>Pads ESP packets with additional data to have a consistent ESP packet size for improved Traffic Flow Confidentiality. The padding defines the minimum size of all ESP packets sent. <p>The default value of 0 disables TFC padding, the special value <i>mtu</i> adds TFC padding to create a packet size equal to the Path Maximum Transfer Unit.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.replay_window</b> [32]</dt> 
<dd>IPsec replay window to configure for this CHILD_SA. Larger values than the default of 32 are supported using the Netlink backend only, a value of 0 disables IPsec replay protection.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.per_cpu_sas</b> [no]</dt> 
<dd>Enable per-CPU CHILD_SAs. Requires <i>trap</i> in <b>start_action</b>.  <p>The value <i>encap</i> enables a special type of UDP encapsulation (requires enabling <b>encap</b> for the connection if there is no NAT), where a random source port is used for each outbound per-CPU SA (the destination port for all of them remains 4500). This allows using the port for RSS if the SPI can't be used. Note that this type of behavior is not standardized and not negotiated. So regardless of whether the option is enabled, inbound per-CPU SAs with UDP-encapsulation always have the source port set to 0 as the peer's random port is unknown if it has this option enabled.</p>  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.hw_offload</b> [no]</dt> 
<dd>Enable hardware offload for this CHILD_SA, if supported by the IPsec implementation. The values <i>crypto</i> or <i>packet</i> enforce crypto or full packet offloading and the installation will fail if the selected mode is not supported by either kernel or device. On Linux, <i>packet</i> also offloads policies, including trap policies. The value <i>auto</i> enables full packet or crypto offloading, if either is supported, but the installation does not fail otherwise.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.copy_df</b> [yes]</dt> 
<dd>Whether to copy the DF bit to the outer IPv4 header in tunnel mode. This effectively disables Path MTU discovery (PMTUD). Controlling this behavior is not supported by all kernel interfaces.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.copy_ecn</b> [yes]</dt> 
<dd>Whether to copy the ECN (Explicit Congestion Notification) header field to/from the outer IP header in tunnel mode. Controlling this behavior is not supported by all kernel interfaces.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.copy_dscp</b> [out]</dt> 
<dd>Whether to copy the DSCP (Differentiated Services Field Codepoint) header field to/from the outer IP header in tunnel mode. The value <i>out</i> only copies the field from the inner to the outer header, the value <i>in</i> does the opposite and only copies the field from the outer to the inner header when decapsulating, the value <i>yes</i> copies the field in both directions, and the value <i>no</i> disables copying the field altogether. Setting this to <i>yes</i> or <i>in</i> could allow an attacker to adversely affect other traffic at the receiver, which is why the default is <i>out</i>. Controlling this behavior is not supported by all kernel interfaces.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.icmp</b> [no]</dt> 
<dd>ICMP error messages, such as Destination Unreachable, Time Exceeded or Fragmentation Needed, may be generated by a host whose IP address isn't included in the negotiated traffic selectors and therefore doesn't match the IPsec policies. If this option is enabled and the kernel supports it, such packets may still be forwarded. As ICMP errors contain parts of the IP packet that triggered them, the kernel will base its decision on a reverse policy lookup using that IP header.  </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.start_action</b> [none]</dt> 
<dd>Action to perform after loading the configuration. The default of <i>none</i> loads the connection only, which then can be manually initiated or used as a responder configuration. <p>The value <i>trap</i> installs a trap policy, which triggers the tunnel as soon as matching traffic has been detected. The value <i>start</i> initiates the connection actively. These two modes can be combined with <i>trap|start</i>, to immediately initiate a connection for which trap policies have been installed.</p> <p>When unloading or replacing a CHILD_SA configuration having a <b>start_action</b> different from <i>none</i>, the inverse action is performed. Configurations with <i>start</i> get closed, while such with <i>trap</i> get uninstalled (both happens for connections with <i>trap|start</i>).</p>   </dd> 
<dt><b>connections.&lt;conn&gt;.children.&lt;child&gt;.close_action</b> [none]</dt> 
<dd>Action to perform after a CHILD_SA gets closed by the peer. The default of <i>none</i> does not take any action, <i>trap</i> installs a trap policy for the CHILD_SA (note that this is redundant if <b>start_action</b> includes <i>trap</i>). <i>start</i> tries to immediately re-create the CHILD_SA. <p><b>close_action</b> does not provide any guarantee that the CHILD_SA is kept alive. It acts on explicit close messages only, but not on negotiation failures. Use trap policies to reliably re-create failed CHILD_SAs.</p>  </dd> 
<dt><b>secrets</b></dt> 
<dd>Section defining secrets for IKE/EAP/XAuth authentication and private key decryption. The <b>secrets</b> section takes sub-sections having a specific prefix which defines the secret type. <p>It is not recommended to define any private key decryption passphrases, as then there is no real security benefit in having encrypted keys. Either store the key unencrypted or enter the keys manually when loading credentials.</p>  </dd> 
<dt><b>secrets.eap&lt;suffix&gt;</b></dt> 
<dd>EAP secret section for a specific secret. Each EAP secret is defined in a unique section having the <i>eap</i> prefix. EAP secrets are used for XAuth authentication as well.  </dd> 
<dt><b>secrets.eap&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of the EAP/XAuth secret. It may either be an ASCII string, a hex encoded string if it has a <i>0x</i> prefix or a Base64 encoded string if it has a <i>0s</i> prefix in its value.  </dd> 
<dt><b>secrets.eap&lt;suffix&gt;.id&lt;suffix&gt;</b> []</dt> 
<dd>Identity the EAP/XAuth secret belongs to. Multiple unique identities may be specified, each having an <i>id</i> prefix, if a secret is shared between multiple users.  </dd> 
<dt><b>secrets.xauth&lt;suffix&gt;</b></dt> 
<dd>XAuth secret section for a specific secret. <b>xauth</b> is just an alias for <b>eap</b>, secrets under both section prefixes are used for both EAP and XAuth authentication.  </dd> 
<dt><b>secrets.ntlm&lt;suffix&gt;</b></dt> 
<dd>NTLM secret section for a specific secret. Each NTLM secret is defined in a unique section having the <i>ntlm</i> prefix. NTLM secrets may only be used for EAP-MSCHAPv2 authentication.  </dd> 
<dt><b>secrets.ntlm&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of the NTLM secret, which is the NT Hash of the actual secret, that is, MD4(UTF-16LE(secret)). The resulting 16-byte value may either be given as a hex encoded string with a <i>0x</i> prefix or as a Base64 encoded string with a <i>0s</i> prefix.  </dd> 
<dt><b>secrets.ntlm&lt;suffix&gt;.id&lt;suffix&gt;</b> []</dt> 
<dd>Identity the NTLM secret belongs to. Multiple unique identities may be specified, each having an <i>id</i> prefix, if a secret is shared between multiple users.  </dd> 
<dt><b>secrets.ike&lt;suffix&gt;</b></dt> 
<dd>IKE preshared secret section for a specific secret. Each IKE PSK is defined in a unique section having the <i>ike</i> prefix.  </dd> 
<dt><b>secrets.ike&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of the IKE preshared secret. It may either be an ASCII string, a hex encoded string if it has a <i>0x</i> prefix or a Base64 encoded string if it has a <i>0s</i> prefix in its value.  </dd> 
<dt><b>secrets.ike&lt;suffix&gt;.id&lt;suffix&gt;</b> []</dt> 
<dd>IKE identity the IKE preshared secret belongs to. Multiple unique identities may be specified, each having an <i>id</i> prefix, if a secret is shared between multiple peers.  </dd> 
<dt><b>secrets.ppk&lt;suffix&gt;</b></dt> 
<dd>Postquantum Preshared Key (PPK) section for a specific secret. Each PPK is defined in a unique section having the <i>ppk</i> prefix.  </dd> 
<dt><b>secrets.ppk&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of the PPK. It may either be an ASCII string, a hex encoded string if it has a <i>0x</i> prefix or a Base64 encoded string if it has a <i>0s</i> prefix in its value. Should have at least 256 bits of entropy for 128-bit security.  </dd> 
<dt><b>secrets.ppk&lt;suffix&gt;.id&lt;suffix&gt;</b> []</dt> 
<dd>PPK identity the PPK belongs to. Multiple unique identities may be specified, each having an <i>id</i> prefix, if a secret is shared between multiple peers.  </dd> 
<dt><b>secrets.private&lt;suffix&gt;</b></dt> 
<dd>Private key decryption passphrase for a key in the <i>private</i> folder.  </dd> 
<dt><b>secrets.private&lt;suffix&gt;.file</b> []</dt> 
<dd>File name in the <i>private</i> folder for which this passphrase should be used.  </dd> 
<dt><b>secrets.private&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of decryption passphrase for private key.  </dd> 
<dt><b>secrets.rsa&lt;suffix&gt;</b></dt> 
<dd>Private key decryption passphrase for a key in the <i>rsa</i> folder.  </dd> 
<dt><b>secrets.rsa&lt;suffix&gt;.file</b> []</dt> 
<dd>File name in the <i>rsa</i> folder for which this passphrase should be used.  </dd> 
<dt><b>secrets.rsa&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of decryption passphrase for RSA key.  </dd> 
<dt><b>secrets.ecdsa&lt;suffix&gt;</b></dt> 
<dd>Private key decryption passphrase for a key in the <i>ecdsa</i> folder.  </dd> 
<dt><b>secrets.ecdsa&lt;suffix&gt;.file</b> []</dt> 
<dd>File name in the <i>ecdsa</i> folder for which this passphrase should be used.  </dd> 
<dt><b>secrets.ecdsa&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of decryption passphrase for ECDSA key.  </dd> 
<dt><b>secrets.pkcs8&lt;suffix&gt;</b></dt> 
<dd>Private key decryption passphrase for a key in the <i>pkcs8</i> folder.  </dd> 
<dt><b>secrets.pkcs8&lt;suffix&gt;.file</b> []</dt> 
<dd>File name in the <i>pkcs8</i> folder for which this passphrase should be used.  </dd> 
<dt><b>secrets.pkcs8&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of decryption passphrase for PKCS#8 key.  </dd> 
<dt><b>secrets.pkcs12&lt;suffix&gt;</b></dt> 
<dd>PKCS#12 decryption passphrase for a container in the <i>pkcs12</i> folder.  </dd> 
<dt><b>secrets.pkcs12&lt;suffix&gt;.file</b> []</dt> 
<dd>File name in the <i>pkcs12</i> folder for which this passphrase should be used.  </dd> 
<dt><b>secrets.pkcs12&lt;suffix&gt;.secret</b> []</dt> 
<dd>Value of decryption passphrase for PKCS#12 container.  </dd> 
<dt><b>secrets.token&lt;suffix&gt;</b></dt> 
<dd>Definition for a private key that's stored on a token/smartcard.  </dd> 
<dt><b>secrets.token&lt;suffix&gt;.handle</b> []</dt> 
<dd>Hex-encoded CKA_ID of the private key on the token.  </dd> 
<dt><b>secrets.token&lt;suffix&gt;.slot</b> []</dt> 
<dd>Optional slot number to access the token.  </dd> 
<dt><b>secrets.token&lt;suffix&gt;.module</b> []</dt> 
<dd>Optional PKCS#11 module name to access the token.  </dd> 
<dt><b>secrets.token&lt;suffix&gt;.pin</b> []</dt> 
<dd>Optional PIN required to access the key on the token. If none is provided the user is prompted during an interactive --load-creds call.  </dd> 
<dt><b>pools</b></dt> 
<dd>Section defining named pools. Named pools may be referenced by connections with the <b>pools</b> option to assign virtual IPs and other configuration attributes.  </dd> 
<dt><b>pools.&lt;name&gt;</b></dt> 
<dd>Section defining a single pool with a unique name.  </dd> 
<dt><b>pools.&lt;name&gt;.addrs</b> []</dt> 
<dd>Subnet or range defining addresses allocated in pool. Accepts a single CIDR subnet defining the pool to allocate addresses from or an address range (&lt;from&gt;-&lt;to&gt;). If the address in CIDR notation is not the network ID of the subnet (e.g. 10.1.0.5/24 instead of 10.1.0.0/24), addresses below it won't be allocated to clients (they could e.g. be assigned manually to internal hosts like the VPN server itself). Pools must be unique and non-overlapping.  </dd> 
<dt><b>pools.&lt;name&gt;.&lt;attr&gt;</b> []</dt> 
<dd>Comma separated list of additional attributes of type <b>&lt;attr&gt;</b>. The attribute type may be one of <i>dns</i>, <i>nbns</i>, <i>dhcp</i>, <i>netmask</i>, <i>server</i>, <i>subnet</i>, <i>p_cscf</i>, <i>split_include</i> and <i>split_exclude</i> to define addresses or CIDR subnets for the corresponding attribute types. Alternatively, <b>&lt;attr&gt;</b> can be a numerical identifier, for which string attribute values are accepted as well.  </dd> 
<dt><b>authorities</b></dt> 
<dd>Section defining attributes of certification authorities.  </dd> 
<dt><b>authorities.&lt;name&gt;</b></dt> 
<dd>Section defining a certification authority with a unique name.  </dd> 
<dt><b>authorities.&lt;name&gt;.cacert</b> []</dt> 
<dd>CA certificate belonging to the certification authority. The certificates may use a relative path from the <b>swanctl</b> <i>x509ca</i> directory or an absolute path. <p>Configure one of <i>cacert</i>, <i>file</i>, or <i>handle</i> per section.</p>  </dd> 
<dt><b>authorities.&lt;name&gt;.file</b> []</dt> 
<dd>Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. <p>Configure one of <i>cacert</i>, <i>file</i>, or <i>handle</i> per section.</p>  </dd> 
<dt><b>authorities.&lt;name&gt;.handle</b> []</dt> 
<dd>Hex-encoded CKA_ID of the CA certificate on a token. <p>Configure one of <i>cacert</i>, <i>file</i>, or <i>handle</i> per section.</p>  </dd> 
<dt><b>authorities.&lt;name&gt;.slot</b> []</dt> 
<dd>Optional slot number of the token that stores the CA certificate.  </dd> 
<dt><b>authorities.&lt;name&gt;.module</b> []</dt> 
<dd>Optional PKCS#11 module name.  </dd> 
<dt><b>authorities.&lt;name&gt;.crl_uris</b> []</dt> 
<dd>Comma-separated list of CRL distribution points (ldap, http, or file URI).  </dd> 
<dt><b>authorities.&lt;name&gt;.ocsp_uris</b> []</dt> 
<dd>Comma-separated list of OCSP URIs.  </dd> 
<dt><b>authorities.&lt;name&gt;.cert_uri_base</b> []</dt> 
<dd>Defines the base URI for the Hash and URL feature supported by IKEv2. Instead of exchanging complete certificates, IKEv2 allows one to send an URI that resolves to the DER encoded certificate. The certificate URIs are built by appending the SHA1 hash of the DER encoded certificates to this base URI.  </dd>
</dl> <h2>FILES</h2>
<pre>/etc/swanctl/swanctl.conf       configuration file</pre> <h2>SEE ALSO</h2>
<p><b>swanctl</b>(8)</p>
