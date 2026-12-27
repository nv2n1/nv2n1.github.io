---
title: "dnssec-revoke(1)"
name: "dnssec-revoke"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-revoke/"
description: "dnssec-revoke – set the REVOKED bit on a DNSSEC key"
---

<p>dnssec-revoke – set the REVOKED bit on a DNSSEC key</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-revoke [-hr] [-v level] [-V] [-K directory] [-E engine] [-f] [-R] {keyfile}</code></pre><h2>DESCRIPTION</h2>
<p><b>dnssec-revoke</b> reads a DNSSEC key file, sets the REVOKED bit on the key as defined in <b>RFC 5011</b> &lt;https://datatracker.ietf.org/doc/html/rfc5011.html&gt;, and creates a new pair of key files containing the now-revoked key.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>This option emits a usage message and exits.</dd>
</dl><dl> 
<dt><b>-K directory</b></dt> 
<dd>This option sets the directory in which the key files are to reside.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>This option indicates to remove the original keyset files after writing the new keyset files.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the cryptographic hardware to use, when applicable. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>This option indicates a forced overwrite and causes <b>dnssec-revoke</b> to write the new key pair, even if a file already exists matching the algorithm and key ID of the revoked key.</dd>
</dl><dl> 
<dt><b>-R</b></dt> 
<dd>This option prints the key tag of the key with the REVOKE bit set, but does not revoke the key.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b>, BIND 9 Administrator Reference Manual, <b>RFC 5011</b> &lt;https://datatracker.ietf.org/doc/html/rfc5011.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
