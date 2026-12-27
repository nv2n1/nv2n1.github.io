---
title: "dnssec-keygen(1)"
name: "dnssec-keygen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-keygen/"
description: "dnssec-keygen – DNSSEC key generation tool"
---

<p>dnssec-keygen – DNSSEC key generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-keygen [-3] [-A date/offset] [-a algorithm] [-b keysize] [-C] [-c class] [-D date/offset] [-d bits] [-D sync date/offset] [-E engine] [-f flag] [-F] [-G] [-h] [-I date/offset] [-i interval] [-K directory] [-k policy] [-L ttl] [-l file] [-n nametype] [-M tag_min:tag_max] [-P date/offset] [-P sync date/offset] [-p protocol] [-q] [-R date/offset] [-S key] [-s strength] [-T rrtype] [-t type] [-V] [-v level] {name}</code></pre><h2>DESCRIPTION</h2>
<p><b>dnssec-keygen</b> generates keys for DNSSEC (Secure DNS), as defined in <b>RFC 2535</b> &lt;https://datatracker.ietf.org/doc/html/rfc2535.html&gt; and <b>RFC 4034</b> &lt;https://datatracker.ietf.org/doc/html/rfc4034.html&gt;.</p>
<p>The <b>name</b> of the key is specified on the command line. For DNSSEC keys, this must match the name of the zone for which the key is being generated.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-3</b></dt> 
<dd>This option uses an NSEC3-capable algorithm to generate a DNSSEC key. If this option is used with an algorithm that has both NSEC and NSEC3 versions, then the NSEC3 version is selected; for example, <b>dnssec-keygen -3 -a RSASHA1</b> specifies the NSEC3RSASHA1 (deprecated) algorithm.</dd>
</dl><dl> 
<dt><b>-a algorithm</b></dt> 
<dd>This option selects the cryptographic algorithm. For DNSSEC keys, the value of <b>algorithm</b> must be one of RSASHA1 (deprecated), NSEC3RSASHA1 (deprecated), RSASHA256, RSASHA512, ECDSAP256SHA256, ECDSAP384SHA384, ED25519, or ED448. <p>These values are case-insensitive. In some cases, abbreviations are supported, such as ECDSA256 for ECDSAP256SHA256 and ECDSA384 for ECDSAP384SHA384. If RSASHA1 (deprecated) is specified along with the <b>-3</b> option, NSEC3RSASHA1 (deprecated) is used instead.</p> <p>This parameter <i>must</i> be specified except when using the <b>-S</b> option, which copies the algorithm from the predecessor key.</p> <p>In prior releases, HMAC algorithms could be generated for use as TSIG keys, but that feature was removed in BIND 9.13.0. Use <b>tsig-keygen</b> to generate TSIG keys.</p> </dd>
</dl><dl> 
<dt><b>-b keysize</b></dt> 
<dd>This option specifies the number of bits in the key. The choice of key size depends on the algorithm used: RSA keys must be between 1024 and 4096 bits; Diffie-Hellman keys must be between 128 and 4096 bits. Elliptic curve algorithms do not need this parameter. <p>If the key size is not specified, some algorithms have pre-defined defaults. For example, RSA keys for use as DNSSEC zone-signing keys have a default size of 1024 bits; RSA keys for use as key-signing keys (KSKs, generated with <b>-f KSK</b>) default to 2048 bits.</p> </dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>This option enables compatibility mode, which generates an old-style key, without any timing metadata. By default, <b>dnssec-keygen</b> includes the key's creation date in the metadata stored with the private key; other dates may be set there as well, including publication date, activation date, etc. Keys that include this data may be incompatible with older versions of BIND; the <b>-C</b> option suppresses them.</dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option indicates that the DNS record containing the key should have the specified class. If not specified, class IN is used.</dd>
</dl><dl> 
<dt><b>-d bits</b></dt> 
<dd>This option specifies the key size in bits. For the algorithms RSASHA1, NSEC3RSASA1, RSASHA256, and RSASHA512 the key size must be between 1024 and 4096 bits; DH size is between 128 and 4096 bits. This option is ignored for algorithms ECDSAP256SHA256, ECDSAP384SHA384, ED25519, and ED448.</dd>
</dl><dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the cryptographic hardware to use, when applicable. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-f flag</b></dt> 
<dd>This option sets the specified flag in the flag field of the KEY/DNSKEY record. The only recognized flags are ZSK (Zone-Signing Key), KSK (Key-Signing Key) and REVOKE. <p>Note that ZSK is not a physical flag in the DNSKEY record, it is merely used to explicitly tell that you want to create a ZSK. Setting <b>-f</b> in conjunction with <b>-k</b> will result in generating keys that only match the given role set with this option.</p> </dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>This options turns on FIPS (US Federal Information Processing Standards) mode if the underlying crytographic library supports running in FIPS mode.</dd>
</dl><dl> 
<dt><b>-G</b></dt> 
<dd>This option generates a key, but does not publish it or sign with it. This option is incompatible with <b>-P</b> and <b>-A</b>.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints a short summary of the options and arguments to <b>dnssec-keygen</b>.</dd>
</dl><dl> 
<dt><b>-K directory</b></dt> 
<dd>This option sets the directory in which the key files are to be written.</dd>
</dl><dl> 
<dt><b>-k policy</b></dt> 
<dd>This option creates keys for a specific <b>dnssec-policy</b>. If a policy uses multiple keys, <b>dnssec-keygen</b> generates multiple keys. This also creates a &quot;.state&quot; file to keep track of the key state. <p>This option creates keys according to the <b>dnssec-policy</b> configuration, hence it cannot be used at the same time as many of the other options that <b>dnssec-keygen</b> provides.</p> </dd>
</dl><dl> 
<dt><b>-L ttl</b></dt> 
<dd>This option sets the default TTL to use for this key when it is converted into a DNSKEY RR. This is the TTL used when the key is imported into a zone, unless there was already a DNSKEY RRset in place, in which case the existing TTL takes precedence. If this value is not set and there is no existing DNSKEY RRset, the TTL defaults to the SOA TTL. Setting the default TTL to <b>0</b> or <b>none</b> is the same as leaving it unset.</dd>
</dl><dl> 
<dt><b>-l file</b></dt> 
<dd>This option provides a configuration file that contains a <b>dnssec-policy</b> statement (matching the policy set with <b>-k</b>).</dd>
</dl><dl> 
<dt><b>-M tag_min:tag_max</b></dt> 
<dd>This option sets the range of acceptable key tag values that <b>dnssec-keygen</b> will produce. If the key tag of the new key or the key tag of the revoked version of the new key is outside this range, the new key will be rejected and another new key will be generated. This is designed to be used when generating keys in a multi-signer scenario, where each operator is given a range of key tags to prevent collisions among different operators. The valid values for <b>tag_min</b> and <b>tag_max</b> are [0..65535]. The default allows all key tag values to be produced. This option is ignored when <b>-k policy</b> is specified.</dd>
</dl><dl> 
<dt><b>-n nametype</b></dt> 
<dd>This option specifies the owner type of the key. The value of <b>nametype</b> must either be ZONE (for a DNSSEC zone key (KEY/DNSKEY)), HOST or ENTITY (for a key associated with a host (KEY)), USER (for a key associated with a user (KEY)), or OTHER (DNSKEY). These values are case-insensitive. The default is ZONE for DNSKEY generation.</dd>
</dl><dl> 
<dt><b>-p protocol</b></dt> 
<dd>This option sets the protocol value for the generated key, for use with <b>-T KEY</b>. The protocol is a number between 0 and 255. The default is 3 (DNSSEC). Other possible values for this argument are listed in <b>RFC 2535</b> &lt;https://datatracker.ietf.org/doc/html/rfc2535.html&gt; and its successors.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>This option sets quiet mode, which suppresses unnecessary output, including progress indication. Without this option, when <b>dnssec-keygen</b> is run interactively to generate an RSA or DSA key pair, it prints a string of symbols to <b>stderr</b> indicating the progress of the key generation. A <b>.</b> indicates that a random number has been found which passed an initial sieve test; <b>+</b> means a number has passed a single round of the Miller-Rabin primality test; and a space ( ) means that the number has passed all the tests and is a satisfactory key.</dd>
</dl><dl> 
<dt><b>-S key</b></dt> 
<dd>This option creates a new key which is an explicit successor to an existing key. The name, algorithm, size, and type of the key are set to match the existing key. The activation date of the new key is set to the inactivation date of the existing one. The publication date is set to the activation date minus the prepublication interval, which defaults to 30 days.</dd>
</dl><dl> 
<dt><b>-s strength</b></dt> 
<dd>This option specifies the strength value of the key. The strength is a number between 0 and 15, and currently has no defined purpose in DNSSEC.</dd>
</dl><dl> 
<dt><b>-T rrtype</b></dt> 
<dd>This option specifies the resource record type to use for the key. <b>rrtype</b> must be either DNSKEY or KEY. The default is DNSKEY when using a DNSSEC algorithm, but it can be overridden to KEY for use with SIG(0).</dd>
</dl><dl> 
<dt><b>-t type</b></dt> 
<dd>This option indicates the type of the key for use with <b>-T KEY</b>. <b>type</b> must be one of AUTHCONF, NOAUTHCONF, NOAUTH, or NOCONF. The default is AUTHCONF. AUTH refers to the ability to authenticate data, and CONF to the ability to encrypt data.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level.</dd>
</dl><h2>TIMING OPTIONS</h2>
<p>Dates can be expressed in the format YYYYMMDD or YYYYMMDDHHMMSS (which is the format used inside key files), or 'Day Mon DD HH:MM:SS YYYY' (as printed by <b>dnssec-settime -p</b>), or UNIX epoch time (as printed by <b>dnssec-settime -up</b>), or the literal <b>now</b>.</p>
<p>The argument can be followed by <b>+</b> or <b>-</b> and an offset from the given time. The literal <b>now</b> can be omitted before an offset. The offset can be followed by one of the suffixes <b>y</b>, <b>mo</b>, <b>w</b>, <b>d</b>, <b>h</b>, or <b>mi</b>, so that it is computed in years (defined as 365 24-hour days, ignoring leap years), months (defined as 30 24-hour days), weeks, days, hours, or minutes, respectively. Without a suffix, the offset is computed in seconds.</p>
<p>To unset a date, use <b>none</b>, <b>never</b>, or <b>unset</b>.</p> <dl> 
<dt><b>-P date/offset</b></dt> 
<dd>This option sets the date on which a key is to be published to the zone. After that date, the key is included in the zone but is not used to sign it. If not set, and if the <b>-G</b> option has not been used, the default is the current date.</dd>
</dl> <dl> 
<dt><b>sync date/offset</b></dt> 
<dd>This option sets the date on which CDS and CDNSKEY records that match this key are to be published to the zone.</dd>
</dl>
<dl> 
<dt><b>-A date/offset</b></dt> 
<dd>This option sets the date on which the key is to be activated. After that date, the key is included in the zone and used to sign it. If not set, and if the <b>-G</b> option has not been used, the default is the current date. If set, and <b>-P</b> is not set, the publication date is set to the activation date minus the prepublication interval.</dd>
</dl><dl> 
<dt><b>-R date/offset</b></dt> 
<dd>This option sets the date on which the key is to be revoked. After that date, the key is flagged as revoked. It is included in the zone and is used to sign it.</dd>
</dl><dl> 
<dt><b>-I date/offset</b></dt> 
<dd>This option sets the date on which the key is to be retired. After that date, the key is still included in the zone, but it is not used to sign it.</dd>
</dl><dl> 
<dt><b>-D date/offset</b></dt> 
<dd>This option sets the date on which the key is to be deleted. After that date, the key is no longer included in the zone. (However, it may remain in the key repository.)</dd>
</dl> <dl> 
<dt><b>sync date/offset</b></dt> 
<dd>This option sets the date on which the CDS and CDNSKEY records that match this key are to be deleted.</dd>
</dl>
<dl> 
<dt><b>-i interval</b></dt> 
<dd>This option sets the prepublication interval for a key. If set, then the publication and activation dates must be separated by at least this much time. If the activation date is specified but the publication date is not, the publication date defaults to this much time before the activation date; conversely, if the publication date is specified but not the activation date, activation is set to this much time after publication. <p>If the key is being created as an explicit successor to another key, then the default prepublication interval is 30 days; otherwise it is zero.</p> <p>As with date offsets, if the argument is followed by one of the suffixes <b>y</b>, <b>mo</b>, <b>w</b>, <b>d</b>, <b>h</b>, or <b>mi</b>, the interval is measured in years, months, weeks, days, hours, or minutes, respectively. Without a suffix, the interval is measured in seconds.</p> </dd>
</dl><h2>GENERATED KEYS</h2>
<p>When <b>dnssec-keygen</b> completes successfully, it prints a string of the form <b>Knnnn.+aaa+iiiii</b> to the standard output. This is an identification string for the key it has generated.</p> <ul> <li><b>nnnn</b> is the key name.</li> <li><b>aaa</b> is the numeric representation of the algorithm.</li> <li><b>iiiii</b> is the key identifier (or footprint).</li>
</ul><p><b>dnssec-keygen</b> creates two files, with names based on the printed string. <b>Knnnn.+aaa+iiiii.key</b> contains the public key, and <b>Knnnn.+aaa+iiiii.private</b> contains the private key.</p>
<p>The <b>.key</b> file contains a DNSKEY or KEY record. When a zone is being signed by <b>named</b> or <b>dnssec-signzone -S</b>, DNSKEY records are included automatically. In other cases, the <b>.key</b> file can be inserted into a zone file manually or with an <b>$INCLUDE</b> statement.</p>
<p>The <b>.private</b> file contains algorithm-specific fields. For obvious security reasons, this file does not have general read permission.</p> <h2>EXAMPLE</h2>
<p>To generate an ECDSAP256SHA256 zone-signing key for the zone <b>example.com</b>, issue the command:</p>
<p><b>dnssec-keygen -a ECDSAP256SHA256 example.com</b></p>
<p>The command prints a string of the form:</p>
<p><b>Kexample.com.+013+26160</b></p>
<p>In this example, <b>dnssec-keygen</b> creates the files <b>Kexample.com.+013+26160.key</b> and <b>Kexample.com.+013+26160.private</b>.</p>
<p>To generate a matching key-signing key, issue the command:</p>
<p><b>dnssec-keygen -a ECDSAP256SHA256 -f KSK example.com</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-signzone/">dnssec-signzone</a>(8)</b>, BIND 9 Administrator Reference Manual, <b>RFC 2539</b> &lt;https://datatracker.ietf.org/doc/html/rfc2539.html&gt;, <b>RFC 2845</b> &lt;https://datatracker.ietf.org/doc/html/rfc2845.html&gt;, <b>RFC 4034</b> &lt;https://datatracker.ietf.org/doc/html/rfc4034.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
