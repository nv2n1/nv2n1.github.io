---
title: "iked(8)"
name: "iked"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iked/"
description: "iked – Internet Key Exchange version 2 (IKEv2) daemon"
---

<p><code>iked</code> – Internet Key Exchange version 2 (IKEv2) daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>iked</code></td> <td>[<code>-dnSTtVv</code>] [<code>-D</code> <var>macro</var>=<var>value</var>] [<code>-f</code> <var>file</var>] [<code>-p</code> <var>udpencap_port</var>] [<code>-s</code> <var>socket</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>iked</code> is an Internet Key Exchange (IKEv2) daemon which performs mutual authentication and which establishes and maintains IPsec flows and security associations (SAs) between the two peers.</p>
<p>The IKEv2 protocol is defined in RFC 7296, which combines and updates the previous standards: ISAKMP/Oakley (RFC 2408), IKE (RFC 2409), and the Internet DOI (RFC 2407). <code>iked</code> only supports the IKEv2 protocol; support for ISAKMP/Oakley and IKEv1 is provided by isakmpd(8).</p>
<p><code>iked</code> supports mutual authentication using RSA or ECDSA public keys and X.509 certificates. See the PUBLIC KEY AUTHENTICATION section below and PKI AND CERTIFICATE AUTHORITY COMMANDS in ikectl(8) for more information about creating and maintaining the public key infrastructure.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-D</code> <var>macro</var>=<var>value</var></dt> 
<dd>Define <var>macro</var> to be set to <var>value</var> on the command line. Overrides the definition of <var>macro</var> in the configuration file.</dd> 
<dt><code>-d</code></dt> 
<dd>Do not daemonize and log to <i>stderr</i>.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Use <var>file</var> as the configuration file, instead of the default /etc/iked.conf.</dd> 
<dt><code>-n</code></dt> 
<dd>Configtest mode. Only check the configuration file for validity.</dd> 
<dt><code>-p</code> <var>udpencap_port</var></dt> 
<dd>Specify the listen port for encapsulated UDP that the daemon will bind to as well as the UDP encapsulation port set in resulting IPsec SAs. In order to receive UDP encapsulated IPsec packets on ports other than 4500, the <i>net.inet.esp.udpencap_port</i> <a href="/docs/linux/man/2-sysctl/">sysctl</a>(2) variable has to be set accordingly. Implies -t.</dd> 
<dt><code>-S</code></dt> 
<dd>Start <code>iked</code> in passive mode. See the <code>set passive</code> option in iked.conf(5) for more information.</dd> 
<dt><code>-s</code> <var>socket</var></dt> 
<dd>Use <var>socket</var> as the control socket, instead of the default /var/run/iked.sock.</dd> 
<dt><code>-T</code></dt> 
<dd>Disable NAT-Traversal and do not propose NAT-Traversal support to the peers.</dd> 
<dt><code>-t</code></dt> 
<dd>Enforce NAT-Traversal and only listen to NAT-Traversal messages. This option is only recommended for testing; the default is to negotiate NAT-Traversal with the peers.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the version and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Produce more verbose output.</dd>
</dl> <h2>PUBLIC KEY AUTHENTICATION</h2>
<p>It is possible to store trusted public keys to make them directly usable by <code>iked</code>, bypassing the need to use certificates. The keys should be saved in PEM format (see openssl(1)) and named and stored as follows:</p>
 <dl> 
<dt>For IPv4 identities:</dt> 
<dd>/etc/iked/pubkeys/ipv4/A.B.C.D</dd> 
<dt>For IPv6 identities:</dt> 
<dd>/etc/iked/pubkeys/ipv6/abcd:abcd::ab:bc</dd> 
<dt>For FQDN identities:</dt> 
<dd>/etc/iked/pubkeys/fqdn/foo.bar.org</dd> 
<dt>For UFQDN identities:</dt> 
<dd>/etc/iked/pubkeys/ufqdn/user@foo.bar.org</dd>
</dl> <p>Depending on the <code>srcid</code> and <code>dstid</code> specifications in iked.conf(5), keys may be named after their IPv4 address, IPv6 address, fully qualified domain name (FQDN) or user fully qualified domain name (UFQDN).</p>
<p>For example, <code>iked</code> can authenticate using the pre-generated keys if the local public key, by default /etc/iked/local.pub, is copied to the remote gateway as /etc/iked/pubkeys/ipv4/local.gateway.ip.address and the remote gateway's public key is copied to the local gateway as /etc/iked/pubkeys/ipv4/remote.gateway.ip.address. Of course, new keys may also be generated (the user is not required to use the pre-generated keys). In this example, <code>srcid</code> and <code>dstid</code> would also have to be set to the specified addresses in iked.conf(5).</p> <h2>FILES</h2>
<dl> 
<dt>/etc/iked.conf</dt> 
<dd>The default <code>iked</code> configuration file.</dd> 
<dt>/etc/iked/ca/</dt> 
<dd>The directory where CA certificates are kept.</dd> 
<dt>/etc/iked/certs/</dt> 
<dd>The directory where IKE certificates are kept, both the local certificate(s) and those of the peers, if a choice to have them kept permanently has been made.</dd> 
<dt>/etc/iked/crls/</dt> 
<dd>The directory where CRLs are kept.</dd> 
<dt>/etc/iked/private/</dt> 
<dd>The directory where local private keys used for public key authentication are kept. The file local.key is used to store the local private key.</dd> 
<dt>/etc/iked/pubkeys/</dt> 
<dd>The directory in which trusted public keys are kept. The keys must be named in the fashion described above.</dd> 
<dt>/var/run/iked.sock</dt> 
<dd>The default <code>iked</code> control socket.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iked.conf(5), ikectl(8), isakmpd(8)</p> <h2>STANDARDS</h2>
<p><cite>C. Kaufman, P. Hoffman, Y. Nir, P. Eronen, and T. Kivinen, Internet Key Exchange Protocol Version 2 (IKEv2), RFC 7296, October 2014.</cite></p> <h2>HISTORY</h2>
<p>The <code>iked</code> program first appeared in OpenBSD 4.8.</p> <h2>AUTHORS</h2>
<p>The <code>iked</code> program was written by Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt;.</p>
