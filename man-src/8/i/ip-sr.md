---
title: "ip-sr(8)"
name: "ip-sr"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-sr/"
description: "ip-sr – IPv6 Segment Routing management"
---

<p>ip-sr – IPv6 Segment Routing management</p> <h2>SYNOPSIS</h2>
<p>ip sr { COMMAND | help }</p><p>ip sr hmac show</p><p>ip sr hmac set KEYID ALGO</p><p>ip sr tunsrc show</p><p>ip sr tunsrc set ADDRESS</p><h2>DESCRIPTION</h2>
<p>The <b>ip sr</b> command is used to configure IPv6 Segment Routing (SRv6) internal parameters.</p>
<p>Those parameters include the mapping between an HMAC key ID and its associated hashing algorithm and secret, and the IPv6 address to use as source for encapsulated packets.</p>
<p>The <b>ip sr hmac set</b> command prompts for a newline-terminated &quot;passphrase&quot; that will be used as the HMAC secret for the corresponding key ID. This &quot;passphrase&quot; is <i>not</i> stretched, and it is used directly as the HMAC key. Therefore it <i>must</i> have enough entropy to be used as a key. For example, a correct use would be to use a passphrase that was generated using <b>head -c 32 /dev/random | base64 -w 0</b>.</p>
<p>A blank &quot;passphrase&quot; removes the mapping.</p>
<p>The currently supported algorithms for <i>ALGO</i> are <b>sha1</b> and <b>sha256</b>.</p>
<p>If the tunnel source is set to the address :: (which is the default), then an address of the egress interface will be selected. As this operation may hinder performances, it is recommended to set a non-default address.</p>
 <h2>EXAMPLES</h2> <h3>Configure an HMAC mapping for key ID 42 and hashing algorithm SHA-256</h3>
<pre># ip sr hmac set 42 sha256</pre> <h3>Set the tunnel source address to 2001:db8::1</h3>
<pre># ip sr tunsrc set 2001:db8::1</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip-route/">ip-route</a></b>(8)</p>
 <h2>BUGS</h2>
<p><b>ip sr hmac set</b> does not stretch the passphrase.</p>
 <h2>AUTHOR</h2>
<p>David Lebrun &lt;david.lebrun@uclouvain.be&gt;</p>
