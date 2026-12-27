---
title: "dnssec-ksr(1)"
name: "dnssec-ksr"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-ksr/"
description: "dnssec-ksr – create signed key response (SKR) files for offline KSK setups"
---

<p>dnssec-ksr – create signed key response (SKR) files for offline KSK setups</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-ksr [-E engine] [-e date/offset] [-F] [-f file] [-h] [-i date/offset] [-K directory] [-k policy] [-l file] [-o] [-V] [-v level] {command} {zone}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dnssec-ksr</b> can be used to issue several commands that are needed to generate presigned RRsets for a zone where the private key file of the Key Signing Key (KSK) is typically offline. This requires Zone Signing Keys (ZSKs) to be pregenerated, and the DNSKEY, CDNSKEY, and CDS RRsets to be already signed in advance.</p>
<p>The latter is done by creating Key Signing Requests (KSRs) that can be imported to the environment where the KSK is available. Once there, this program can create Signed Key Responses (SKRs) that can be loaded by an authoritative DNS server.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the cryptographic hardware to use, when applicable. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-e date/offset</b></dt> 
<dd>This option sets the end date for which keys or SKRs need to be generated (depending on the command).</dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>This options turns on FIPS (US Federal Information Processing Standards) mode if the underlying crytographic library supports running in FIPS mode.</dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>This option sets the SKR file to be signed when issuing a <b>sign</b> command.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints a short summary of the options and arguments to <b>dnssec-ksr</b>.</dd>
</dl><dl> 
<dt><b>-i date/offset</b></dt> 
<dd>This option sets the start date for which keys or SKRs need to be generated (depending on the command).</dd>
</dl><dl> 
<dt><b>-K directory</b></dt> 
<dd>This option sets the directory in which the key files are to be read or written (depending on the command).</dd>
</dl><dl> 
<dt><b>-k policy</b></dt> 
<dd>This option sets the specific <b>dnssec-policy</b> for which keys need to be generated, or signed.</dd>
</dl><dl> 
<dt><b>-l file</b></dt> 
<dd>This option provides a configuration file that contains a <b>dnssec-policy</b> statement (matching the policy set with <b>-k</b>).</dd>
</dl><dl> 
<dt><b>-o</b></dt> 
<dd>Normally when pregenerating keys, ZSKs are created. When this option is set, create KSKs instead.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level. Level 1 is intended to be usefully verbose for general users; higher levels are intended for developers.</dd>
</dl><p><b>command</b></p> <p>The KSR command to be executed. See below for the available commands.</p><p><b>zone</b></p> <p>The name of the zone for which the KSR command is being executed.</p><h2>COMMANDS</h2> <dl> 
<dt><b>keygen</b></dt> 
<dd>Pregenerate a number of keys, given a DNSSEC policy and an interval. The number of generated keys depends on the interval and the key lifetime.</dd>
</dl><dl> 
<dt><b>request</b></dt> 
<dd>Create a Key Signing Request (KSR), given a DNSSEC policy and an interval. This will generate a file with a number of key bundles, where each bundle contains the currently published ZSKs (according to the timing metadata).</dd>
</dl><dl> 
<dt><b>sign</b></dt> 
<dd>Sign a Key Signing Request (KSR), given a DNSSEC policy and an interval, creating a Signed Key Response (SKR). This will add the corresponding DNSKEY, CDS, and CDNSKEY records for the KSK that is being used for signing.</dd>
</dl><h2>EXIT STATUS</h2>
<p>The <b>dnssec-ksr</b> command exits 0 on success, or non-zero if an error occurred.</p> <h2>EXAMPLES</h2>
<p>When you need to generate ZSKs for the zone &quot;example.com&quot; for the next year, given a <b>dnssec-policy</b> named &quot;mypolicy&quot;:</p> 
<pre>dnssec-ksr -i now -e +1y -k mypolicy -l named.conf keygen example.com
</pre>
<p>Creating a KSR for the same zone and period can be done with:</p> 
<pre>dnssec-ksr -i now -e +1y -k mypolicy -l named.conf request example.com &gt; ksr.txt
</pre>
<p>Typically you would now transfer the KSR to the system that has access to the KSK.</p>
<p>Signing the KSR created above can be done with:</p> 
<pre>dnssec-ksr -i now -e +1y -k kskpolicy -l named.conf -f ksr.txt sign example.com
</pre>
<p>Make sure that the DNSSEC parameters in <b>kskpolicy</b> match those in <b>mypolicy</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b>, <b><a href="/docs/linux/man/8-dnssec-signzone/">dnssec-signzone</a>(8)</b>, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
