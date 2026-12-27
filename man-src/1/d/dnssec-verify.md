---
title: "dnssec-verify(1)"
name: "dnssec-verify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-verify/"
description: "dnssec-verify – DNSSEC zone verification tool"
---

<p>dnssec-verify – DNSSEC zone verification tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-verify [-c class] [-E engine] [-I input-format] [-J filename] [-o origin] [-q] [-v level] [-V] [-x] [-z] {zonefile}</code></pre><h2>DESCRIPTION</h2>
<p><b>dnssec-verify</b> verifies that a zone is fully signed for each algorithm found in the DNSKEY RRset for the zone, and that the NSEC/NSEC3 chains are complete.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c class</b></dt> 
<dd>This option specifies the DNS class of the zone.</dd>
</dl><dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the cryptographic hardware to use, when applicable. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-I input-format</b></dt> 
<dd>This option sets the format of the input zone file. Possible formats are <b>text</b> (the default) and <b>raw</b>. This option is primarily intended to be used for dynamic signed zones, so that the dumped zone file in a non-text format containing updates can be verified independently. This option is not useful for non-dynamic zones.</dd>
</dl><dl> 
<dt><b>-J filename</b></dt> 
<dd>This option tells <b>dnssec-verify</b> to read the journal from the given file when loading the zone file.</dd>
</dl><dl> 
<dt><b>-o origin</b></dt> 
<dd>This option indicates the zone origin. If not specified, the name of the zone file is assumed to be the origin.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>This option sets quiet mode, which suppresses output. Without this option, when <b>dnssec-verify</b> is run it prints to standard output the number of keys in use, the algorithms used to verify the zone was signed correctly, and other status information. With this option, all non-error output is suppressed, and only the exit code indicates success.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>This option verifies only that the DNSKEY RRset is signed with key-signing keys. Without this flag, it is assumed that the DNSKEY RRset is signed by all active keys. When this flag is set, it is not an error if the DNSKEY RRset is not signed by zone-signing keys. This corresponds to the <b>-x option in dnssec-signzone</b>.</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>This option indicates that the KSK flag on the keys should be ignored when determining whether the zone is correctly signed. Without this flag, it is assumed that there is a non-revoked, self-signed DNSKEY with the KSK flag set for each algorithm, and that RRsets other than DNSKEY RRset are signed with a different DNSKEY without the KSK flag set. <p>With this flag set, BIND 9 only requires that for each algorithm, there be at least one non-revoked, self-signed DNSKEY, regardless of the KSK flag state, and that other RRsets be signed by a non-revoked key for the same algorithm that includes the self-signed key; the same key may be used for both purposes. This corresponds to the <b>-z option in dnssec-signzone</b>.</p> </dd>
</dl><dl> 
<dt><b>zonefile</b></dt> 
<dd>This option indicates the file containing the zone to be signed.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-signzone/">dnssec-signzone</a>(8)</b>, BIND 9 Administrator Reference Manual, <b>RFC 4033</b> &lt;https://datatracker.ietf.org/doc/html/rfc4033.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
