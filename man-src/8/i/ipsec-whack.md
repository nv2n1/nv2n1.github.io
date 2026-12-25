---
title: "ipsec-whack(8)"
name: "ipsec-whack"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-whack/"
description: "ipsec-whack – ipsec whack : IPsec IKE keying daemon low-level control interface"
---

<p>ipsec-whack – ipsec whack : IPsec IKE keying daemon low-level control interface</p> <h2>SYNOPSIS</h2>
<p>ipsec whack [--help] [--version]</p><p>ipsec whack --name connection-name [[--ipv4] | [--ipv6]] [[--tunnelipv4] | [--tunnelipv6]] [--id identity] [--host ip-address] [--cert friendly_name] [--ckaid CKAID] [--ca distinguished name] [--groups access control groups] [--sendcert yes | forced | always | ifasked | no | never] [--sendca none | issuer | all] [--certtype number] [--ikeport portnumber] [--nexthop ip-address] [[--client subnet] | [--subnet subnet]] [--clientprotoport protocol/port] [--fragmentation yes | no | force] [--narrowing yes | no] [--sourceip ip-address] [--interface-ip ip-address/mask] [--xauthserver] [--xauthclient] [--modecfgserver] [--modecfgclient] [--modecfgdns ip-address, ip-address, ...] [--modecfgdomains DNS-domain, DNS-domain, ...] [--modecfgbanner login-banner] [--dnskeyondemand] [--updown updown] --to [--id identity] [--host ip-address] [--cert friendly_name] [--ckaid CKAID] [--ca distinguished name] [--groups access control groups] [--sendcert yes | always | ifasked | no | never] [--certtype number] [--ikeport port-number] [--nexthop ip-address] [--subnet subnet] [--client subnet] [--clientprotoport protocol/port] [--sourceip ip-address] [--interface-ip ip-address/mask] [--xauthserver] [--xauthclient] [--modecfgserver] [--modecfgclient] [--modecfgdns ip-address, ip-address, ...] [--modecfgdomains DNS-domain, DNS-domain, ...] [--dnskeyondemand] [--updown updown]</p><p>[--tunnel] [--psk] [--rsasig] [--encapsulation [yes] | [no] | [auto]] [--encrypt] [--authenticate] [--compress] [--pfs] [--pfsgroup [modp1024] | [modp1536] | [modp2048] | [modp3072] | [modp4096] | [modp6144] | [modp8192] | [dh22] | [dh23] | [dh24]] [--ikelifetime seconds] [--ipseclifetime seconds] [--rekeymargin seconds] [--rekeyfuzz percentage] [--esp esp-algos] [--dontrekey] [--aggrmode] [--modecfgpull] [--metric metric] [--nflog-group nflognum] [--conn-mark mark/mask] [[--dpddelay seconds] | [--dpdtimeout seconds]] [--no-keep-alive] [[--initiateontraffic] | [--pass] | [--drop] | [--reject]] [[--failnone] | [--failpass] | [--faildrop] | [--failreject]] [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack --keyid id [--addkey] [--pubkeyrsa key] [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack --listen | --unlisten [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack --ddos-auto | --ddos-busy | --ddos-unlimited [--rundir path] [--ctlsocket path/file]</p><p>ipsec whack --route | --unroute --name connection-name [--rundir path] [--ctlsocket path/file]</p><p>ipsec whack --initiate --name connection [--remote-host ip-address] [--xauthuser user] [--xauthpass pass] [--asynchronous]</p><p>ipsec whack --down --name connection [--asynchronous]</p><p>ipsec whack {--rekey-ike | --rekey-child | --delete-ike | --delete-child | --down-ike | --down-child} --name connection [--asynchronous]</p><p>ipsec whack --global-redirect yes|no|auto</p><pre><code>ipsec whack
    --global-redirect-to ip-address(es)
ipsec whack [--name connection-name]
    --redirect-to ip-address(es)</code></pre><p>ipsec whack [[--tunnelipv4] | [--tunnelipv6]] --oppohere ip-address --oppothere ip-address --opposport port --oppodport port --oppoproto protocol</p><p>ipsec whack --crash [ipaddress]</p><p>ipsec whack --name connection-name --delete [--label string]</p><p>ipsec whack --deletestate state-number [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack --deleteuser --name username [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack [--name connection-name] {--debug help | none | base | cpu-usage | class} | {--no-debug class} | {--impair help | none | behaviour} | {--no-impair behaviour}</p><p>ipsec whack [--utc] [--listall] [--listpubkeys] [--listcerts] [--listcacerts] [--listcrls]</p><p>ipsec whack [--utc] [--rereadsecrets] [--fetchcrls] [--rereadall]</p><p>ipsec whack --ddns</p><p>ipsec whack --listevents</p><p>ipsec whack --purgeocsp</p><p>ipsec whack --status --addresspoolstatus --briefstatus --connectionstatus --fipsstatus --processstatus --shuntstatus --trafficstatus [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack --globalstatus --clearstats [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack [--ike-socket-bufsize bufsize] [--ike-socket-errqueue-toggle] [--rundir path] [--ctlsocket path/file] [--label string]</p><p>ipsec whack --shutdown [--rundir path] [--ctlsocket path/file] [--label string] [--leave-state]</p><h2>DESCRIPTION</h2>
<p><b>ipsec whack</b> is an auxiliary program to allow requests to be made to a running <i>pluto</i>. <b>whack</b> uses a UNIX domain socket to speak to <i>pluto</i> (by default, /run/pluto/pluto.ctl).</p>
<p><b>whack</b> has an intricate argument syntax. This syntax allows many different functions to be specified. The help form shows the usage or version information. The connection form gives <i>pluto</i> a description of a potential connection. The public key form informs <i>pluto</i> of the RSA public key for a potential peer. The delete form deletes a connection description and all SAs corresponding to it. The listen form tells <i>pluto</i> to start or stop listening on the public interfaces for IKE requests from peers. The route form tells <b>pluto</b> to set up routing for a connection; the unroute form undoes this. The initiate form tells <b>pluto</b> to negotiate an SA corresponding to a connection. The terminate form tells <b>pluto</b> to remove all SAs corresponding to a connection, including those being negotiated. The status form displays the <i>pluto</i>'s internal state. The debug form tells <b>pluto</b> to change the selection of debugging output &quot;on the fly&quot;. The shutdown form tells <b>pluto</b> to shut down, deleting all SAs.</p>
<p>The crash option asks pluto to consider a particularly target IP to have crashed, and to attempt to restart all connections with that IP address as a gateway. In general, you should use Dead Peer Detection to detect this kind of situation automatically, but this is not always possible.</p>
<p>Most options are specific to one of the forms, and will be described with that form. There are three options that apply to all forms.</p>
<p><b>--ctlsocket </b><b></b><i>/run/pluto/pluto.ctl</i></p>
<p><i>file</i> is used as the UNIX domain socket for talking to <i>pluto</i>. Use either this option or <b>--rundir</b>, but not both.</p>
<p><b>--rundir </b><b></b><i>path</i></p>
<p><i>path</i> where the UNIX domain socket for talking to the <i>pluto</i>, the <i>pluto.pid</i> file and the <i>pluto.ctl</i> files are found. Use either this option or <i>--ctlsocket</i>, but not both.</p>
<p><b>--label </b><b></b><i>string</i></p>
<p>Adds the string to all error messages generated by <b>whack</b>.</p>
<p>The help form of <b>whack</b> is self-explanatory.</p>
<p><b>--help</b></p>
<p>Display the usage message.</p>
<p><b>--version</b></p>
<p>Display the version of <i>whack</i>.</p>
<p>The connection form describes a potential connection to <b>pluto</b>. <i>pluto</i> needs to know what connections can and should be negotiated. When <i>pluto</i> is the initiator, it needs to know what to propose. When <b>pluto</b> is the responder, it needs to know enough to decide whether is is willing to set up the proposed connection.</p>
<p>The description of a potential connection can specify a large number of details. Each connection has a unique name. This name will appear in a updown shell command, so it should not contain punctuation that would make the command ill-formed.</p>
<p><b>--name </b><b></b><i>connection-name</i></p>
<p>Sets the name of the connection.</p>
<p>The topology of a connection is symmetric, so to save space here is half a picture:</p>
<p>   client_subnet&lt;--&gt;host:ikeport&lt;--&gt;nexthop&lt;---</p>
<p>A similar trick is used in the flags. The same flag names are used for both ends. Those before the <b>--to</b> flag describe the left side and those afterwards describe the right side. When <b>pluto</b> attempts to use the connection, it decides whether it is the left side or the right side of the connection, based on the IP numbers of its interfaces.</p>
<p><b>--id </b><b></b><i>id</i></p>
<p>The identity of the end. Currently, this can be an IP address (specified as dotted quad or as a Fully Qualified Domain Name, which will be resolved immediately) or as a Fully Qualified Domain Name itself (prefixed by &quot;@&quot; to signify that it should not be resolved), or as user@FQDN, or an X.509 DN. <b>pluto</b> only authenticates the identity, and does not use it for addressing, so, for example, an IP address need not be the one to which packets are to be sent. If the option is absent, the identity defaults to the IP address specified by <b>--host</b>.</p>
<p><b>--host </b><b></b><i>ip-address</i>, <b>--host </b><b></b><i>%any</i>, <b>--host </b><b></b><i>%opportunistic</i></p>
<p>The IP address of the end (generally the public interface). If <b>pluto</b> is to act as a responder for IKE negotiations initiated from unknown IP addresses (the &quot;Road Warrior&quot; case), the IP address should be specified as <i>%any</i> (currently, the obsolete notation 0.0.0.0 is also accepted for this). If <b>pluto</b> is to opportunistically initiate the connection, use <i>%opportunistic</i></p>
<p><b>--cert </b><b></b><i>friendly_name</i></p>
<p>The friendly_name (or nickname) of the X.509 certificate that was used when imported the certificate into the NSS database. See <b>ipsec.conf</b>(5) on how to extract this from the PKCS#12 file.</p>
<p><b>--ckaid </b><b></b><i>CKAID</i></p>
<p>The CKAID of the X.509 certificate or host key.</p><p>For X.509 certificates, the CKAID is either the certificate's SubjectKeyIdentifier or the public key's SHA1 fingerprint (when the SubjectKeyIdentifier isn't specified). For host keys the CKAID is the SHA1 fingerprint of the public key.</p> <p><b>--ca </b><b></b><i>distinguished name</i></p>
<p>The X.509 Certificate Authority's Distinguished Name (DN) used as trust anchor for this connection. This is the CA certificate that signed the host certificate, as well as the certificate of the incoming client.</p>
<p><b>--groups </b><b></b><i>access control groups</i></p>
<p>The access control groups used.</p>
<p><b>--sendcert</b> <i>yes|forced|always|ifasked|no|never</i></p>
<p>Whether or not to send our X.509 certificate credentials. This could potentially give an attacker too much information about which identities are allowed to connect to this host. The default is to use <i>ifasked</i> when we are a Responder, and to use <i>yes</i> (which is the same as <i>forced</i> and <i>always</i> if we are an Initiator. The values <i>no</i> and <i>never</i> are equivalent. NOTE: &quot;forced&quot; does not seem to be actually implemented - do not use it.</p>
<p><b>--sendca</b> <i>none|issuer|all</i></p>
<p>How much of our available X.509 trust chain to send with the end certificate, excluding any root CAs. Specifying <i>issuer</i> sends just the issuing intermediate CA, while <i> all</i> will send the entire chain of intermediate CAs.<i>none</i> will not send any CA certs. The default is <i>none</i> which maintains the current libreswan behavior.</p>
<p><b>--certtype </b><b></b><i>number</i></p>
<p>The X.509 certificate type number.</p>
<p><b>--ikeport </b><b></b><i>port-number</i></p>
<p>The UDP port that IKE listens to on that host. The default is 500. (<b>pluto</b> on this machine uses the port specified by its own command line argument, so this only affects where <i>pluto</i> sends messages.)</p>
<p><b>--nexthop </b><b></b><i>ip-address</i></p>
<p>Where to route packets for the peer's client (presumably for the peer too, but it will not be used for this). When <b>pluto</b> installs an IPsec SA, it issues a route command. It uses the nexthop as the gateway. The default is the peer's IP address (this can be explicitly written as <i>%direct</i>; the obsolete notation 0.0.0.0 is accepted). This option is necessary if <b>pluto</b>'s host's interface used for sending packets to the peer is neither point-to-point nor directly connected to the peer.</p>
<p><b>--subnet </b><b></b><i>subnet</i>, <b>--client </b><b></b><i>subnet</i></p>
<p>The subnet for which the IPsec traffic will be destined. If not specified, the host will be the client. The subnet can be specified using the general form <i>address</i>/<i>mask</i>. The most convenient form of the <i>mask</i> is a decimal integer, specifying the number of leading one bits in the mask. So, for example, 10.0.0.0/8 would specify the class A network &quot;Net 10&quot;.</p>
<p><b>--clientprotoport </b><b></b><i>protocol</i><b>/</b><b></b><i>port</i></p>
<p>Specify the Port Selectors (filters) to be used on this connection. The general form is <i>protocol</i>/<i>port</i>. This is most commonly used to limit the connection to L2TP traffic only by specifying a value of <i>17/1701</i> for UDP (protocol 17) and port 1701. The notation <i>17/%any</i> can be used to allow all UDP traffic and is needed for L2TP connections with Windows XP machines before Service Pack 2.</p>
<p><b>--narrowing</b> <i>yes|no|auto</i></p>
<p>IKEv2 (RFC5996) Section 2.9 Traffic Selector narrowing options. See <b>narrowing</b> in <b>ipsec.conf</b>(5).</p>
<p><b>--sourceip </b><b></b><i>ip-address</i></p>
<p>The IP address for this host to use when transmitting a packet to the remote IPsec gateway itself. This option is used to make the gateway itself use its internal IP, which is part of the <b>--client </b><b></b><i>subnet</i>. Otherwise it will use its nearest IP address, which is its public IP address, which is not part of the subnet-subnet IPsec tunnel, and would therefore not get encrypted.</p>
<p><b>--xauthserver</b></p>
<p>This end is an xauthserver. It will lookup the xauth user name and password and verify this before allowing the connection to get established.</p>
<p><b>--xauthclient</b></p>
<p>This end is an xauthclient. To bring this connection up with the <b>--initiate</b> also requires the client to specify <b>--xauthuser </b><b></b><i>username</i> and <b>--xauthpass </b><b></b><i>password</i></p>
<p><b>--xauthuser</b></p>
<p>The username for the xauth authentication.This option is normally passed along by <b>ipsec-up</b>(8) when an xauth connection is started using <b>ipsec up </b><b></b><i>connection</i>.</p>
<p><b>--xauthpass</b></p>
<p>The password for the xauth authentication. This option is normally passed along by <b>ipsec-up</b>(8) when an xauth connection is started using <b>ipsec up </b><b></b><i>connection</i>.</p>
<p><b>--modecfgserver</b></p>
<p>This end is an Mode Config server.</p>
<p><b>--modecfgclient</b></p>
<p>This end is an Mode Config client.</p>
<p><b>--modecfgdns</b></p>
<p>A comma separated list of DNS server IP's to pass along to connecting clients.</p>
<p><b>--modecfgdomains</b></p>
<p>A comma separated list of internal DNS domains to pass along to connecting clients.</p>
<p><b>--dnskeyondemand</b></p>
<p>Specifies that when an RSA public key is needed to authenticate this host, and it isn't already known, fetch it from DNS.</p>
<p><b>--updown </b><b></b><i>updown</i></p>
<p>Specifies an external shell command to be run whenever <b>pluto</b> brings up or down a connection. The script is used to build a shell command, so it may contain positional parameters, but ought not to have punctuation that would cause the resulting command to be ill-formed. The default is <i>ipsec _updown</i>. Pluto passes a dozen environment variables to the script about the connection involved.</p>
<p><b>--to</b></p>
<p>Separates the specification of the left and right ends of the connection. Pluto tries to decide whether it is <i>left</i> or <i>right</i> based on the information provided on both sides of this option.</p>
<p>The potential connection description also specifies characteristics of rekeying and security.</p>
<p><b>--psk</b></p>
<p>Propose and allow preshared secret authentication for IKE peers. This authentication requires that each side use the same secret. May be combined with <b>--rsasig</b>; at least one must be specified.</p>
<p><b>--rsasig</b></p>
<p>Propose and allow RSA signatures for authentication of IKE peers. This authentication requires that each side have have a private key of its own and know the public key of its peer. May be combined with <b>--psk</b>; at least one must be specified.</p>
<p><b>--encrypt</b></p>
<p>All proposed or accepted IPsec SAs will include non-null ESP. The actual choices of transforms are wired into <b>pluto</b>.</p>
<p><b>--authenticate</b></p>
<p>All proposed IPsec SAs will include AH. All accepted IPsec SAs will include AH or ESP with authentication. The actual choices of transforms are wired into <i>pluto</i>. Note that this has nothing to do with IKE authentication.</p>
<p><b>--compress</b></p>
<p>All proposed IPsec SAs will include IPCOMP (compression).</p>
<p><b>--tunnel</b></p>
<p>The IPsec SA should use tunneling. Implicit if the SA is for clients. Must only be used with <b>--authenticate</b> or <b>--encrypt</b>.</p>
<p><b>--ipv4</b></p>
<p>The host addresses will be interpreted as IPv4 addresses. This is the default. Note that for a connection, all host addresses must be of the same Address Family (IPv4 and IPv6 use different Address Families).</p>
<p><b>--ipv6</b></p>
<p>The host addresses (including nexthop) will be interpreted as IPv6 addresses. Note that for a connection, all host addresses must be of the same Address Family (IPv4 and IPv6 use different Address Families).</p>
<p><b>--tunnelipv4</b></p>
<p>The client addresses will be interpreted as IPv4 addresses. The default is to match what the host will be. This does not imply <b>--tunnel</b> so the flag can be safely used when no tunnel is actually specified. Note that for a connection, all tunnel addresses must be of the same Address Family.</p>
<p><b>--tunnelipv6</b></p>
<p>The client addresses will be interpreted as IPv6 addresses. The default is to match what the host will be. This does not imply <b>--tunnel</b> so the flag can be safely used when no tunnel is actually specified. Note that for a connection, all tunnel addresses must be of the same Address Family.</p>
<p><b>--pfs</b></p>
<p>There should be Perfect Forward Secrecy - new keying material will be generated for each IPsec SA when running Quick Mode in IKEv1 or Create Child in IKEv2. Without this option, the SAKMP SA keying material is used instead. <b>pluto</b> will propose the same group that was used with the original IKE SA.</p>
<p><b>--pfsgroup </b><b></b><i>modp-group</i></p>
<p>Sets the Diffie-Hellman group used. Currently the following values are supported: <i>modp1536</i> (DHgroup 5), <i>modp2048</i> (DHgroup 14), <i>modp3072</i> (DHgroup 15), <i>modp4096</i> (DHgroup 16), <i>modp6144</i> (DHgroup 17), and <i>modp8192</i> (DHgroup 18). It is possible to support the weak and broken <i>modp1024</i> (DHgroup 2), but this requires a manual recompile and is strongly discouraged.</p>
<p><b>--esp </b><b></b><i>esp-algos</i></p>
<p>ESP encryption/authentication algorithm to be used for the connection (phase2 aka IPsec SA). The options must be suitable as a value of <b>ipsec-spi</b>(8). See <b>ipsec.conf</b>(5) for a detailed description of the algorithm format.</p>
<p><b>--aggrmode</b></p>
<p>This tunnel is using aggressive mode ISAKMP negotiation. The default is main mode. Aggressive mode is less secure than main mode as it reveals your identity to an eavesdropper, but is needed to support road warriors using PSK keys or to interoperate with other buggy implementations insisting on using aggressive mode.</p>
<p><b>--modecfgpull</b></p>
<p>Pull the Mode Config network information from the peer.</p>
<p><b>--dpddelay </b><b></b><i>seconds</i></p>
<p>Set the delay (in seconds) between Dead Peer Detection (RFC 3706) keepalives (R_U_THERE, R_U_THERE_ACK) that are sent for this connection (default 30 seconds).</p>
<p><b>--timeout </b><b></b><i>seconds</i></p>
<p>Set the length of time (in seconds) we will idle without hearing either an R_U_THERE poll from our peer, or an R_U_THERE_ACK reply. After this period has elapsed with no response and no traffic, we will declare the peer dead, and remove the SA (default 120 seconds).</p>
<p><b>--encapsulation</b> <i>yes|no|auto</i></p>
<p>In some cases, for example when ESP packets are filtered or when a broken IPsec peer does not properly recognise NAT, it can be useful to force RFC-3948 encapsulation using this option. It causes pluto lie and tell the remote peer that RFC-3948 encapsulation (ESP in UDP port 4500 packets) is required.</p>
<p>If none of the <b>--encrypt</b>, <b>--authenticate</b>, <b>--compress</b>, or <b>--pfs</b> flags is given, the initiating the connection will only build an ISAKMP SA. For such a connection, client subnets have no meaning and must not be specified.</p>
<p>Apart from initiating directly using the <b>--initiate</b> option, a tunnel can be loaded with a different policy.</p>
<p><b>--initiateontraffic</b></p>
<p>Only initiate the connection when we have traffic to send over the connection.</p>
<p><b>--pass</b></p>
<p>Allow <i>unencrypted</i> traffic to flow until the tunnel is initiated.</p>
<p><b>--drop</b></p>
<p>Drop unencrypted traffic silently.</p>
<p><b>--reject</b></p>
<p>Drop unencrypted traffic silently, but send an ICMP message notifying the other end.</p>
<p>These options need to be documented:</p>
<p><b>--failnone</b></p>
<p>To be documented.</p>
<p><b>--failpass</b></p>
<p>To be documented.</p>
<p><b>--faildrop</b></p>
<p>To be documented.</p>
<p><b>--failreject</b></p>
<p>To be documented.</p>
<p><b>pluto</b> supports various X.509 Certificate related options.</p>
<p><b>--utc</b></p>
<p>Display all times in UTC.</p>
<p><b>--listall</b></p>
<p>Lists all of the X.509 information known to pluto.</p>
<p><b>--listpubkeys</b></p>
<p>List all the public keys that have been successfully loaded.</p>
<p><b>--listcerts</b></p>
<p>List all the X.509 certificates that are currently loaded.</p>
<p><b>--checkpubkeys</b></p>
<p>List all the loaded X.509 certificates that are about to expire or have expired.</p>
<p><b>--listcacerts</b></p>
<p>List all the Certificate Authority X.509 certificates that are currently loaded.</p>
<p><b>--listcrls</b></p>
<p>List all the loaded <i>Certificate Revocation Lists</i> (CRLs).</p>
<p>The corresponding options <b>--rereadsecrets</b>, <b>--rereadall</b>, and <b>--rereadcrls</b> options reread this information from their respective sources, and purge all the online obtained information. The option <b>--listevents</b> lists all pending events, and the <b>--ddns</b> triggers the Dynamic DNS update event that is normally scheduled to run once every minute.</p>
<p><b>--ikelifetime </b><b></b><i>seconds</i></p>
<p>How long <b>pluto</b> will propose that an ISAKMP SA be allowed to live. The default is 28800 (eight hours) and the maximum is 86400 (1 day). This option will not affect what is accepted. <i>pluto</i> will reject proposals that exceed the maximum.</p>
<p><b>--ipseclifetime </b><b></b><i>seconds</i></p>
<p>How long <b>pluto</b> will propose that an IPsec SA be allowed to live. The default is 28800 (eight hours) and the maximum is 86400 (one day). This option will not affect what is accepted. <i>pluto</i> will reject proposals that exceed the maximum.</p>
<p><b>--rekeymargin </b><b></b><i>seconds</i></p>
<p>How long before an SA's expiration should <i>pluto</i> try to negotiate a replacement SA. This will only happen if <i>pluto</i> was the initiator. The default is 540 (nine minutes).</p>
<p><b>--rekeyfuzz </b><b></b><i>percentage</i></p>
<p>Maximum size of random component to add to rekeymargin, expressed as a percentage of rekeymargin. <i>pluto</i> will select a delay uniformly distributed within this range. By default, the percentage will be 100. If greater determinism is desired, specify 0. It may be appropriate for the percentage to be much larger than 100.</p>
<p><b>--dontrekey</b></p>
<p>A misnomer. Only rekey a connection if we were the Initiator and there was recent traffic on the existing connection. This applies to Phase 1 and Phase 2. This is currently the only automatic way for a connection to terminate. It may be useful with Road Warrior or Opportunistic connections. Since SA lifetime negotiation is take-it-or-leave it, a Responder normally uses the shorter of the negotiated or the configured lifetime. This only works because if the lifetime is shorter than negotiated, the Responder will rekey in time so that everything works. This interacts badly with <b>--dontrekey</b>. In this case, the Responder will end up rekeying to rectify a shortfall in an IPsec SA lifetime; for an ISAKMP SA, the Responder will accept the negotiated lifetime.</p>
<p><b>--deletestate </b><b></b><i>state-number</i></p>
<p>The deletestate form deletes the state object with the specified serial number. This is useful for selectively deleting instances of connections.</p>
<p>The route form of the <b>whack</b> command tells <b>pluto</b> to set up routing for a connection. Although like a traditional route, it uses an ipsec device as a virtual interface. Once routing is set up, no packets will be sent &quot;in the clear&quot; to the peer's client specified in the connection. A TRAP shunt eroute will be installed; if outbound traffic is caught, Pluto will initiate the connection. An explicit <b>whack</b> route is not always needed: if it hasn't been done when an IPsec SA is being installed, one will be automatically attempted.</p>
<p><b>--route</b>, <b>--name </b><b></b><i>connection-name</i></p>
<p>When a routing is attempted for a connection, there must not already be a routing for a different connection with the same subnet but different interface or destination, or if there is, it must not be being used by an IPsec SA. Otherwise the attempt will fail.</p>
<p><b>--unroute</b>, <b>--name </b><b></b><i>connection-name</i></p>
<p>The unroute form of the <i>whack</i> command tells <i>pluto</i> to undo a routing. <i>pluto</i> will refuse if an IPsec SA is using the connection. If another connection is sharing the same routing, it will be left in place. Without a routing, packets will be sent without encryption or authentication.</p>
<p>The initiate form tells <b>pluto</b> to initiate a negotiation with another <i>pluto</i> (or other IKE daemon) according to the named connection. Initiation requires a route that <b>--route</b> would provide; if none is in place at the time an IPsec SA is being installed, <i>pluto</i> attempts to set one up.</p>
<p><b>--initiate</b>, <b>--name </b><b></b><i>connection-name</i>, <b>--asynchronous</b></p>
<p>The initiate form of the <i>whack</i> command will relay back from <b>pluto</b> status information via the UNIX domain socket (unless --asynchronous is specified). Currently <i>whack</i> simply copies this to stderr. When the request is finished (eg. the SAs are established or <b>pluto</b> gives up), <b>pluto</b> closes the channel, causing <b>whack</b> to terminate.</p>
<p>The opportunistic initiate form is mainly used for debugging.</p>
<p><b>--tunnelipv4</b>, <b>--tunnelipv6</b>, <b>--oppohere </b><b></b><i>ip-address</i>, <b>--oppothere </b><b></b><i>ip-address</i>, <b>--opposport </b><b></b><i>port</i>, <b>--oppodport </b><b></b><i>port</i>, <b>--oppoproto </b><b></b><i>protocol</i></p>
<p>This will cause <b>pluto</b> to attempt to opportunistically initiate a connection from here to the there, even if a previous attempt had been made. The whack log will show the progress of this attempt.</p>
<p>Rekeying a connection</p>
<p><b>--rekey-ike</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b>, <b>--rekey-child</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b></p>
<p>Initiate a rekey of the connection's established IKE or Child SA.</p>
<p><b>--delete-ike</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b>, <b>--delete-child</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b>, <b>--down-ike</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b>, <b>--down-child</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b></p>
<p>Initiate a delete of the connection's established IKE or Child SA. For <b>--down-ike</b> and <b>--down-child</b> first clear connection's UP policy.</p>
<p>•deleting an IKE SA implicitly deletes all the IKE SA's children (IKEv2)</p>

<p>•any affected connection with policy UP will try to revive (for <b>--down-ike</b> and <b>--down-child</b>, since the connection's UP policy was cleared, will not revive)</p>
 <p>Ending a connection</p>
<p><b>--delete</b> <b>--name </b><b></b><i>connection</i></p>
<p>Delete the specified <i>connection</i>. Any negotiating or established SAs are terminated. Any routing is removed.</p>
<p><b>--down</b> <b>--name </b><b></b><i>connection</i> <b>--asynchronous</b></p>
<p>Delete any Child SAs associated with the connection, and remove UP from the connection's policy (so the connection is no longer required to stay up). If the connection has an IKE SA that is not not shared with other connections then that is also is deleted.</p><p>Since the connection is still in place <b>--down</b> does not prevent new negotiations. For instance, the peer may initiate, or a routed (on-demand) connection will initiate when there is traffic. <b>--unroute</b> will also prevent traffic initiating the connection, and <b>--delete</b> will prevent all negotiation.</p> <p><b>--crash </b><b></b><i>ip-address</i></p>
<p>If the remote peer has crashed, and therefore did not notify us, we keep sending encrypted traffic, and rejecting all plaintext (non-IKE) traffic from that remote peer. The <b>--crash</b> brings our end down as well for all the known connections to the specified <i>ip-address</i>.</p>
<p><i>ip-address</i></p>
<p>If the remote peer has crashed, and therefore did not notify us, we keep sending encrypted traffic, and rejecting all plaintext (non-IKE) traffic from that remote peer. The <b>--crash</b> brings our end down as well for all the known connections to the specified <i>ip-address</i>.</p>
<p>Redirecting clients can be done using IKEv2 redirect mechanism.</p>
<p><b>--global-redirect</b> <i>yes|no|auto</i></p>
<p>The --global-redirect option controls whether <i>pluto</i> will instruct remote peers to redirect IKE/Child SA's during IKE_SA_INIT. Valid options are <i>no</i>, <i>yes</i> and <i>auto</i>, where auto means remote peers will be redirected if DDoS mode is active.</p>
<p><b>--global-redirect-to </b><b></b><i>ip-address(es)</i></p>
<p>The destination, or a list of destinations, where the peers will be redirected.</p>
<p><b>--name </b><b></b><i>connection_name</i>, <b>--redirect-to </b><b></b><i>ip-address(es)</i></p>
<p>The destination, or a list of destinations, where the peers will be redirected. Specifying the connection name is optional. If not specified the mechanism will redirect all currently active peers. If specified, only the peers from connection <i>connection_name</i> will be redirected.</p>
<p>The public key for informs <i>pluto</i> of the RSA public key for a potential peer. Private keys must be kept secret, so they are kept in <b>ipsec.secrets</b>(5).</p>
<p><b>--keyid </b><b></b><i>id</i></p>
<p>Specifies the identity of the peer for which a public key should be used. Its form is identical to the identity in the connection. If no public key is specified, <b>pluto</b> attempts to find KEY records from DNS for the id (if a FQDN) or through reverse lookup (if an IP address). Note that there several interesting ways in which this is not secure.</p>
<p><b>--addkey</b></p>
<p>Specifies that the new key is added to the collection; otherwise the new key replaces any old ones.</p>
<p><b>--pubkeyrsa </b><b></b><i>key</i></p>
<p>Specifies the value of the RSA public key. It is a sequence of bytes as described in RFC 2537 &quot;RSA/MD5 KEYs and SIGs in the Domain Name System (DNS)&quot;. It is base-64 encoded with the prefix 0s prepended.</p>
<p>The listen form tells <b>pluto</b> to start listening for IKE requests on its public interfaces. To avoid race conditions, it is normal to load the appropriate connections into <b>pluto</b> before allowing it to listen. If <b>pluto</b> isn't listening, it is pointless to initiate negotiations, so it will refuse requests to do so. Whenever the listen form is used, <b>pluto</b> looks for public interfaces and will notice when new ones have been added and when old ones have been removed. This is also the trigger for <b>pluto</b> to read the <i>ipsec.secrets</i> file. So listen may useful more than once.</p>
<p><b>--listen</b></p>
<p>Start listening for IKE traffic on public interfaces.</p>
<p><b>--unlisten</b></p>
<p>Stop listening for IKE traffic on public interfaces.</p>
<p>The --ddos-auto, --ddos-busy and --ddos-unlimited options tells <b>pluto</b> to update the DDoS protection state. Normally, these measures are automatically activated or deactivated based on the number of states inside pluto. The busy and unlimited option tells pluto to activate or deactivate the DDoS protection mode manually. One of these DDoS protection methods is to activate IKEv2 DCOOKIEs to defend against spoofed IKE packets.</p>
<p><b>--ddos-busy</b></p>
<p>Place pluto into busy mode and activate anti-DDoS measures.</p>
<p><b>--ddos-unlimited</b></p>
<p>Pull pluto out of busy mode and deactivate anti-DDoS measures.</p>
<p><b>--ddos-auto</b></p>
<p>Activate the built-in detection mechanism for the anti-DDoS measures.</p>
<p>The status form will display information about the internal state of <b>pluto</b>: information about each potential connection, about each state object, and about each shunt that <b>pluto</b> is managing without an associated connection.</p>
<p>Statistics can be seen using <b>ipsec whack --globalstats</b> and reset using <b>ipsec whack --clearstats</b>. This can be used with the munin software to monitor VPN services.</p>
<p><b>--status</b></p>
<p>To be documented.</p>
<p>The trafficstatus form will display the xauth username, add_time and the total in and out bytes of the IPsec SA's.</p>
<p><b>--trafficstatus</b></p>
<p>To be documented</p>
<p>The shutdown form is the proper way to shut down <i>pluto</i>. It will tear down the SAs on this machine that <b>pluto</b> has negotiated. If the <i>--leave-state</i> option is given, it does not delete any connections, and leaves the kernel state in the kernel. Note that the init system used might clean up the kernel state regardless.</p>
<p><b>--shutdown</b></p>
<p>To be documented.</p> <h3>Examples</h3>
<p>It would be normal to start <b>pluto</b> in one of the system initialization scripts. It needs to be run by the superuser. Generally, no arguments are needed. To run in manually, the superuser can simply type</p>
<p>ipsec pluto</p>
<p>The command will immediately return, but a <i>pluto</i> process will be left running, waiting for requests from <b>whack</b> or a peer.</p>
<p>Using <b>whack</b>, several potential connections would be described:</p>
<p>ipsec whack --name silly --host127.0.0.1 --to --host 127.0.0.2 --ikelifetime 900 --ipseclifetime 800 --keyingtries 3</p>
<p>Since this silly connection description specifies neither encryption, authentication, nor tunneling, it could only be used to establish an ISAKMP SA.</p>
<p>ipsec whack --name conn_name --host 10.0.0.1 --client 10.0.1.0/24 --to --host 10.0.0.2 --client 10.0.2.0/24 --encrypt</p>
<p>This is something that must be done on both sides. If the other side is <b>pluto</b>, the same <i>whack</i> command could be used on it (the command syntax is designed to not distinguish which end is ours).</p>
<p>Now that the connections are specified, <i>pluto</i> is ready to handle requests and replies via the public interfaces. We must tell it to discover those interfaces and start accepting messages from peers:</p>
<p>ipsec whack --listen</p>
<p>If we don't immediately wish to bring up a secure connection between the two clients, we might wish to prevent insecure traffic. The routing form asks <b>pluto</b> to cause the packets sent from our client to the peer's client to be routed through the ipsec0 device; if there is no SA, they will be discarded:</p>
<p>ipsec whack --route conn_name</p>
<p>Finally, we are ready to get <b>pluto</b> to initiate negotiation for an IPsec SA (and implicitly, an ISAKMP SA):</p>
<p>ipsec whack --initiate --name conn_name</p>
<p>A small log of interesting events will appear on standard output (other logging is sent to syslog).</p>
<p><b>whack</b> can also be used to terminate <b>pluto</b> cleanly, tearing down all SAs that it has negotiated.</p>
<p>ipsec whack --shutdown</p>
<p>Notification of any IPSEC SA deletion, but not ISAKMP SA deletion is sent to the peer. Unfortunately, such Notification is not reliable. Furthermore, <b>pluto</b> itself ignores Notifications.</p> <h3>XAUTH</h3>
<p>If <b>pluto</b> needs additional authentication, such as defined by the XAUTH specifications, then it may ask <b>whack</b> to prompt the operator for username or passwords. Typically, these will be entered interactively. A GUI that wraps around <b>whack</b> may look for the 041 (username) or 040 (password) prompts, and display them to the user.</p>
<p>For testing purposes, the options <b>--xauthuser </b><b></b><i>user</i> <b>--xauthpass </b><b></b><i>pass</i> may be be given prior to the <b>--initiate</b> to provide responses to the username and password prompts.</p> <h3>The updown command</h3>
<p>Whenever <b>pluto</b> brings a connection up or down, it invokes the updown command. This command is specified using the <b>--updown</b> option. This allows for customized control over routing and firewall manipulation.</p>
<p>The updown is invoked for five different operations. Each of these operations can be for our client subnet or for our host itself.</p>
<p><i>prepare-host</i> or <i>prepare-client</i></p>
<p>is run before bringing up a new connection if no other connection with the same clients is up. Generally, this is useful for deleting a route that might have been set up before <i>pluto</i> was run or perhaps by some agent not known to <b>pluto</b>.</p>
<p><i>route-host</i> or <i>route-client</i></p>
<p>is run when bringing up a connection for a new peer client subnet (even if <i>prepare-host</i> or <i>prepare-client</i> was run). The command should install a suitable route. Routing decisions are based only on the destination (peer's client) subnet address, unlike eroutes which discriminate based on source too.</p>
<p><i>unroute-host</i> or <i>unroute-client</i></p>
<p>is run when bringing down the last connection for a particular peer client subnet. It should undo what the <i>route-host</i> or <i>route-client</i> did.</p>
<p><i>up-host</i> or <i>up-client</i></p>
<p>is run when bringing up a tunnel eroute with a pair of client subnets that does not already have a tunnel eroute. This command should install firewall rules as appropriate. It is generally a good idea to allow IKE messages (UDP port 500) travel between the hosts.</p>
<p><i>down-host</i> or <i>down-client</i></p>
<p>is run when bringing down the eroute for a pair of client subnets. This command should delete firewall rules as appropriate. Note that there may remain some inbound IPsec SAs with these client subnets.</p>
<p>The script is passed a large number of environment variables to specify what needs to be done.</p>
<p><i>PLUTO_VERB</i></p>
<p>specifies the name of the operation to be performed (<i>prepare-host</i>, <i>prepare-client</i>, <i>up-host</i>, <i>up-client</i>, <i>down-host</i>, or <i>down-client</i>). If the address family for security gateway to security gateway communications is IPv6, then a suffix of -v6 is added to the verb.</p>
<p><i>PLUTO_CONNECTION</i></p>
<p>is the name of the connection for which we are routing.</p>
<p><i>PLUTO_NEXT_HOP</i></p>
<p>is the next hop to which packets bound for the peer must be sent.</p>
<p><i>PLUTO_INTERFACE</i></p>
<p>is the name of the ipsec interface to be used.</p>
<p><i>PLUTO_ME</i></p>
<p>is the IP address of our host.</p>
<p><i>PLUTO_MY_CLIENT</i></p>
<p>is the IP address / count of our client subnet. If the client is just the host, this will be the host's own IP address / max (where max is 32 for IPv4 and 128 for IPv6).</p>
<p><i>PLUTO_MY_CLIENT_NET</i></p>
<p>is the IP address of our client net. If the client is just the host, this will be the host's own IP address.</p>
<p><i>PLUTO_MY_CLIENT_MASK</i></p>
<p>is the mask for our client net. If the client is just the host, this will be 255.255.255.255.</p>
<p><i>PLUTO_PEER</i></p>
<p>is the IP address of our peer.</p>
<p><i>PLUTO_PEER_CLIENT</i></p>
<p>is the IP address / count of the peer's client subnet. If the client is just the peer, this will be the peer's own IP address / max (where max is 32 for IPv4 and 128 for IPv6).</p>
<p><i>PLUTO_PEER_CLIENT_NET</i></p>
<p>is the IP address of the peer's client net. If the client is just the peer, this will be the peer's own IP address.</p>
<p><i>PLUTO_PEER_CLIENT_MASK</i></p>
<p>is the mask for the peer's client net. If the client is just the peer, this will be 255.255.255.255.</p>
<p><i>PLUTO_MY_PROTOCOL</i></p>
<p>lists the protocols allowed over this IPsec SA.</p>
<p><i>PLUTO_PEER_PROTOCOL</i></p>
<p>lists the protocols the peer allows over this IPsec SA.</p>
<p><i>PLUTO_MY_PORT</i></p>
<p>lists the ports allowed over this IPsec SA.</p>
<p><i>PLUTO_PEER_PORT</i></p>
<p>lists the ports the peer allows over this IPsec SA.</p>
<p><i>PLUTO_MY_ID</i></p>
<p>lists our id.</p>
<p><i>PLUTO_PEER_ID</i></p>
<p>lists our peer's id.</p>
<p><i>PLUTO_PEER_CA</i></p>
<p>lists the peer's CA.</p>
<p>All output sent by the script to stderr or stdout is logged. The script should return an exit status of 0 if and only if it succeeds.</p>
<p><b>pluto</b> waits for the script to finish and will not do any other processing while it is waiting. The script may assume that <b>pluto</b> will not change anything while the script runs. The script should avoid doing anything that takes much time and it should not issue any command that requires processing by <b>pluto</b>. Either of these activities could be performed by a background subprocess of the script.</p> <h3>Rekeying</h3>
<p>When an SA that was initiated by <i>pluto</i> has only a bit of lifetime left, <i>pluto</i> will initiate the creation of a new SA. This applies to ISAKMP and IPsec SAs. The rekeying will be initiated when the SA's remaining lifetime is less than the rekeymargin plus a random percentage, between 0 and rekeyfuzz, of the rekeymargin.</p>
<p>Similarly, when an SA that was initiated by the peer has only a bit of lifetime left, <b>pluto</b> will try to initiate the creation of a replacement. To give preference to the initiator, this rekeying will only be initiated when the SA's remaining lifetime is half of rekeymargin. If rekeying is done by the responder, the roles will be reversed: the responder for the old SA will be the initiator for the replacement. The former initiator might also initiate rekeying, so there may be redundant SAs created. To avoid these complications, make sure that rekeymargin is generous.</p>
<p>One risk of having the former responder initiate is that perhaps none of its proposals is acceptable to the former initiator (they have not been used in a successful negotiation). To reduce the chances of this happening, and to prevent loss of security, the policy settings are taken from the old SA (this is the case even if the former initiator is initiating). These may be stricter than those of the connection.</p>
<p><b>pluto</b> will not rekey an SA if that SA is not the most recent of its type (IPsec or ISAKMP) for its potential connection. This avoids creating redundant SAs.</p>
<p>The random component in the rekeying time (rekeyfuzz) is intended to make certain pathological patterns of rekeying unstable. If both sides decide to rekey at the same time, twice as many SAs as necessary are created. This could become a stable pattern without the randomness.</p>
<p>Another more important case occurs when a security gateway has SAs with many other security gateways. Each of these connections might need to be rekeyed at the same time. This would cause a high peek requirement for resources (network bandwidth, CPU time, entropy for random numbers). The rekeyfuzz can be used to stagger the rekeying times.</p>
<p>Once a new set of SAs has been negotiated, <i>pluto</i> will never send traffic on a superseded one. Traffic will be accepted on an old SA until it expires.</p> <h3>Selecting a Connection When Responding: Road Warrior Support</h3>
<p>When <b>pluto</b> receives an initial Main Mode message, it needs to decide which connection this message is for. It picks based solely on the source and destination IP addresses of the message. There might be several connections with suitable IP addresses, in which case one of them is arbitrarily chosen. (The ISAKMP SA proposal contained in the message could be taken into account, but it is not.)</p>
<p>The ISAKMP SA is negotiated before the parties pass further identifying information, so all ISAKMP SA characteristics specified in the connection description should be the same for every connection with the same two host IP addresses. At the moment, the only characteristic that might differ is authentication method.</p>
<p>Up to this point, all configuring has presumed that the IP addresses are known to all parties ahead of time. This will not work when either end is mobile (or assigned a dynamic IP address for other reasons). We call this situation &quot;Road Warrior&quot;. It is fairly tricky and has some important limitations, most of which are features of the IKE protocol.</p>
<p>Only the initiator may be mobile: the initiator may have an IP number unknown to the responder. When the responder doesn't recognize the IP address on the first Main Mode packet, it looks for a connection with itself as one end and <i>%any</i> as the other. If it cannot find one, it refuses to negotiate. If it does find one, it creates a temporary connection that is a duplicate except with the <i>%any</i> replaced by the source IP address from the packet; if there was no identity specified for the peer, the new IP address will be used.</p>
<p>When <b>pluto</b> is using one of these temporary connections and needs to find the preshared secret or RSA private key in <i>ipsec.secrets</i>, and the connection specified no identity for the peer, <i>%any</i> is used as its identity. After all, the real IP address was apparently unknown to the configuration, so it is unreasonable to require that it be used in this table.</p>
<p>Part way into the Phase 1 (Main Mode) negotiation using one of these temporary connection descriptions, <i>pluto</i> will receive an Identity Payload. At this point, <b>pluto</b> checks for a more appropriate connection, one with an identity for the peer that matches the payload and would use the same keys as so far used for authentication. If it finds one, it will switch to using this better connection (or a temporary one derived from this, if it has <i>%any</i> for the peer's IP address). It may even turn out that no connection matches the newly discovered identity, including the current connection; if so, <b>pluto</b> terminates negotiation.</p>
<p>Unfortunately, if preshared secret authentication is being used, the Identity Payload is encrypted using this secret, so the secret must be selected by the responder without knowing this payload. This limits there to being at most one preshared secret for all Road Warrior systems connecting to a host. RSA Signature authentication does not require that the responder knows how to select the initiator's public key until after the initiator's Identity Payload is decoded (using the responder's private key, so that must be preselected).</p>
<p>When <b>pluto</b> is responding to a Quick Mode negotiation via one of these temporary connection descriptions, it may well find that the subnets specified by the initiator don't match those in the temporary connection description. If so, it will look for a connection with matching subnets, its own host address, a peer address of <i>%any</i> and matching identities. If it finds one, a new temporary connection is derived from this one and used for the Quick Mode negotiation of IPsec SAs. If it does not find one, <b>pluto</b> terminates negotiation.</p>
<p>Be sure to specify an appropriate nexthop for the responder to send a message to the initiator: <b>pluto</b> has no way of guessing it (if forwarding isn't required, use an explicit <i>%direct</i> as the nexthop and the IP address of the initiator will be filled in; the obsolete notation 0.0.0.0 is still accepted).</p>
<p><b>pluto</b> has no special provision for the initiator side. The current (possibly dynamic) IP address and nexthop must be used in defining connections. These must be properly configured each time the initiator's IP address changes. <i>pluto</i> has no mechanism to do this automatically.</p>
<p>Although we call this Road Warrior Support, it could also be used to support encrypted connections with anonymous initiators. The responder's organization could announce the preshared secret that would be used with unrecognized initiators and let anyone connect. Of course the initiator's identity would not be authenticated.</p>
<p>If any Road Warrior connections are supported, <i>pluto</i> cannot reject an exchange initiated by an unknown host until it has determined that the secret is not shared or the signature is invalid. This must await the third Main Mode message from the initiator. If no Road Warrior connection is supported, the first message from an unknown source would be rejected. This has implications for ease of debugging configurations and for denial of service attacks.</p>
<p>Although a Road Warrior connection must be initiated by the mobile side, the other side can and will rekey using the temporary connection it has created. If the Road Warrior wishes to be able to disconnect, it is probably wise to set <b>--keyingtries</b> to 1 in the connection on the non-mobile side to prevent it trying to rekey the connection. Unfortunately, there is no mechanism to unroute the connection automatically.</p> <h3>Debugging</h3>
<p><b>pluto</b> accepts several optional arguments, useful mostly for debugging. Except for <b>--interface</b>, each should appear at most once.</p>
<p><b>--interface </b><b></b><i>interfacename</i></p>
<p>Specifies that the named real public network interface should be considered. The interface name specified should not be <b>ipsec</b><i>N</i>. If the option doesn't appear, all interfaces are considered. To specify several interfaces, use the option once for each. One use of this option is to specify which interface should be used when two or more share the same IP address.</p>
<p><b>--ikeport </b><b></b><i>port-number</i></p>
<p>Changes the UDP port that <i>pluto</i> will use (default, specified by IANA: 500).</p>
<p><b>--secretsfile </b><b></b><i>file</i></p>
<p>Specifies the file for authentication secrets (default: /etc/ipsec.secrets). This name is subject to &quot;globbing&quot; as in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), so every file with a matching name is processed. Quoting is generally needed to prevent the shell from doing the globbing.</p>
<p><b>--nofork</b></p>
<p>Disable &quot;daemon fork&quot; (default is to fork). In addition, after the lock file and control socket are created, print the line &quot;Pluto initialized&quot; to standard out.</p>
<p><b>--uniqueids</b></p>
<p>If this option has been selected, whenever a new ISAKMP SA is established, any connection with the same Peer ID but a different Peer IP address is unoriented (causing all its SAs to be deleted). This helps clean up dangling SAs when a connection is lost and then regained at another IP address.</p>
<p><b>--force-busy</b></p>
<p>If this option has been selected, pluto will be forced to be &quot;busy&quot;. In this state, which happens when there is a Denial of Service attack, will force pluto to use cookies before accepting new incoming IKE packets. Cookies are send and required in ikev1 Aggressive Mode and in ikev2. This option is mostly used for testing purposes, but can be selected by paranoid administrators as well.</p>
<p><b>--stderrlog</b></p>
<p>Log goes to standard out (default is to use <b>syslogd</b>(8)).</p>
<p><b>pluto</b> is willing to produce a prodigious amount of debugging information. There are several classes of debugging output, and <i>pluto</i> may be directed to produce a selection of them. All lines of debugging output are prefixed with &quot;|&quot; to distinguish them from normal diagnostic messages.</p>
<p>When <b>pluto</b> is invoked, it may be given arguments to specify which debug classes to output. The current options are:</p>
<p><b>--debug help</b> (whack only)</p>
<p>List the debugging classes recognised by <i>pluto</i>.</p>
<p><b>--debug none</b></p>
<p>Disable logging for all debugging classes.</p>
<p><b>--debug base</b></p>
<p>Enable debug-logging.</p>
<p><b>--debug cpu-usage</b></p>
<p>Enable cpu-usage logging.</p>
<p><b>--debug </b><b></b><i>class</i>, <b>--no-debug </b><b></b><i>class</i>, <b>--debug no-</b><b></b><i>class</i></p>
<p>Enable (disable) logging of the specified debugging <i>class</i> (<b>--debug help</b> lists debugging classes supported by this version of <b>pluto</b>).</p>
<p>The debug form of the <b>whack</b> command will change the selection in a running <i>pluto</i>. If a connection name is specified, the flags are added whenever <i>pluto</i> has identified that it is dealing with that connection. Unfortunately, this is often part way into the operation being observed.</p>
<p>For example, to start <b>pluto</b> with both <i>base</i> and <i>cpu-usage</i> debug-logging enabled:</p>

<p>ipsec pluto --debug base --debug cpu-usage</p>
<p>To later change this <b>pluto</b> to disable <i>base</i> debug-logging use either:</p>

<p>ipsec whack --no-debug base</p>
<p>or:</p>

<p>ipsec whack --debug none --debug cpu-usage</p> <h3>Impairing</h3>
<p><b>pluto</b> and <i>whack</i> accept several optional arguments that alter (impair) correct behaviour.</p>
<p>These options are solely intended for use by developers when testing <b>pluto</b>.</p>
<p><b>--impair help</b> (whack only)</p>
<p>List all the behaviours that can be altered (impaired).</p>
<p><b>--impair list</b> (whack only)</p>
<p>List all the behaviours that are currently altered (impaired).</p>
<p><b>--impair none</b></p>
<p>Disable all altered (impaired) behaviours.</p>
<p><b>--impair </b><b></b><i>behaviour</i>, <b>--impair </b><b></b><i>behaviour</i><b>:</b><b></b><i>how</i>, <b>--no-impair </b><b></b><i>behaviour</i></p>
<p>Alter (impair) <b>pluto</b> inducing the (possibly erroneous) <i>behaviour</i>.</p> <h3>Pluto's Behaviour When Things Go Wrong</h3>
<p>When <b>pluto</b> doesn't understand or accept a message, it just ignores the message. It is not yet capable of communicating the problem to the other IKE daemon (in the future it might use Notifications to accomplish this in many cases). It does log a diagnostic.</p>
<p>When <b>pluto</b> gets no response from a message, it resends the same message (a message will be sent at most three times). This is appropriate: UDP is unreliable.</p>
<p>When pluto gets a message that it has already seen, there are many cases when it notices and discards it. This too is appropriate for UDP.</p>
<p>Combine these three rules, and you can explain many apparently mysterious behaviours. In a <b>pluto</b> log, retrying isn't usually the interesting event. The critical thing is either earlier (<b>pluto</b> got a message that it didn't like and so ignored, so it was still awaiting an acceptable message and got impatient) or on the other system (<i>pluto</i> didn't send a reply because it wasn't happy with the previous message).</p> <h3>Notes</h3>
<p>Each IPsec SA is assigned an SPI, a 32-bit number used to refer to the SA. The IKE protocol lets the destination of the SA choose the SPI. The range 0 to 0xFF is reserved for IANA. <i>Pluto</i> also avoids choosing an SPI in the range 0x100 to 0xFFF, leaving these SPIs free for manual keying. Remember that the peer, if not <b>pluto</b>, may well chose SPIs in this range.</p> <h3>Policies</h3>
<p>This catalogue of policies may be of use when trying to configure <b>pluto</b> and another IKE implementation to interoperate.</p>
<p>In Phase 1, only Main Mode is supported. We are not sure that Aggressive Mode is secure. For one thing, it does not support identity protection. It may allow more severe Denial Of Service attacks.</p>
<p>No Informational Exchanges are supported. These are optional and since their delivery is not assured, they must not matter. It is the case that some IKE implementations won't interoperate without Informational Exchanges, but we feel they are broken.</p>
<p>No Informational Payloads are supported. These are optional, but useful. It is of concern that these payloads are not authenticated in Phase 1, nor in those Phase 2 messages authenticated with <a href="/docs/linux/man/3-hash/">HASH</a>(3).</p>
<p>•</p>
<p>Diffie Hellman Group MODP 1536 (5) is supported. Groups MODP768 and MODP 1024 (1 and 2) are not supported because those are too weak.</p>
<p>•</p>
<p>Host authentication can be done by RSA Signatures or Pre-Shared Secrets.</p>
<p>•</p>
<p>TODO! This information is outdated. 3DES CBC (Cypher Block Chaining mode) is the only encryption supported, both for ISAKMP SAs and IPSEC SAs.</p>
<p>•</p>
<p>MD5 and SHA1 hashing are supported for packet authentication in both kinds of SAs.</p>
<p>•</p>
<p>The ESP, AH, or AH plus ESP are supported. If, and only if, AH and ESP are combined, the ESP need not have its own authentication component. The selection is controlled by the --encrypt and --authenticate flags.</p>
<p>•</p>
<p>Each of these may be combined with IPCOMP Deflate compression, but only if the potential connection specifies compression.</p>
<p>•</p>
<p>The IPSEC SAs may be tunnel or transport mode, where appropriate. The --tunnel flag controls this when <i>pluto</i> is initiating.</p>
<p>•</p>
<p>When responding to an ISAKMP SA proposal, the maximum acceptable lifetime is eight hours. The default is one hour. There is no minimum. The --ikelifetime flag controls this when <i>pluto</i> is initiating.</p>
<p>•</p>
<p>When responding to an IPSEC SA proposal, the maximum acceptable lifetime is one day. The default is eight hours. There is no minimum. The --ipseclifetime flag controls this when <b>pluto</b> is initiating.</p>
<p>•</p>
<p>PFS is acceptable, and will be proposed if the --pfs flag was specified. The DH group proposed will be the same as negotiated for Phase 1.</p> <h2>EXIT STATUS</h2>
<p>If <b>ipsec whack</b> detects a problem, it will return an exit status of 1. If it received progress messages from <b>pluto</b>, it returns as status the value of the numeric prefix from the last such message that was not a message sent to syslog or a comment (but the prefix for success is treated as 0). Otherwise, the exit status is 0.</p> <h2>FILES</h2>
<p>/run/pluto/pluto.pid /run/pluto/pluto.ctl /etc/ipsec.secrets /dev/urandom</p> <h2>ENVIRONMENT</h2>
<p>pluto does not use any environment variables</p> <h2>SEE ALSO</h2>
<p>The rest of the Libreswan distribution, in particular <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8).</p>
<p><b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8) is designed to make using <b>pluto</b> more pleasant. Use it!</p>
<p><b>ipsec.secrets</b>(5) describes the format of the secrets file.</p>
<p>For more information on IPsec, the mailing list, and the relevant documents, see:</p>
<p><i></i><b>https://datatracker.ietf.org/wg/ipsecme/charter/</b></p>
<p>At the time of writing, the latest IETF IKE RFC is:</p>
<p>RFC 7296 Internet Key Exchange Protocol Version 2 (IKEv2)</p>
<p>The Libreswan web site &lt;https://libreswan.org&gt; and the mailing lists described there.</p>
<p>The Libreswan wiki &lt;https://libreswan.org/wiki&gt; and the mailing lists described there.</p>
<p>The Libreswan list of implemented RFCs &lt;https://libreswan.org/wiki/Implemented_Standards&gt;</p> <h2>HISTORY</h2>
<p>This code is released under the GPL terms. See the accompanying files CHANGES COPYING and CREDITS.* for more details.</p>
<p>Detailed history (including FreeS/WAN and Openswan) can be found in the docs/ directory.</p> <h2>BUGS</h2>
<p>Please see &lt;<b>https://github.com/libreswan/libreswan/issues</b>&gt; for a list of currently known bugs and missing features.</p>
<p>Bugs should be reported to the &lt;swan-dev@lists.libreswan.org&gt; mailing list.</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
