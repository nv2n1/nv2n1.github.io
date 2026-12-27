---
title: "dnssec-keyfromlabel(1)"
name: "dnssec-keyfromlabel"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-keyfromlabel/"
description: "dnssec-keyfromlabel – DNSSEC key generation tool"
---

<p>dnssec-keyfromlabel – DNSSEC key generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-keyfromlabel {-l label} [-3] [-a algorithm] [-A date/offset] [-c class] [-D date/offset] [-D sync date/offset] [-E engine] [-f flag] [-G] [-I date/offset] [-i interval] [-k] [-K directory] [-L ttl] [-M tag_min:tag_max] [-n nametype] [-P date/offset] [-P sync date/offset] [-p protocol] [-R date/offset] [-S key] [-t type] [-v level] [-V] [-y] {name}</code></pre><h2>DESCRIPTION</h2>
<p><b>dnssec-keyfromlabel</b> generates a pair of key files that reference a key object stored in a cryptographic hardware service module (HSM). The private key file can be used for DNSSEC signing of zone data as if it were a conventional signing key created by <b>dnssec-keygen</b>, but the key material is stored within the HSM and the actual signing takes place there.</p>
<p>The <b>name</b> of the key is specified on the command line. This must match the name of the zone for which the key is being generated.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a algorithm</b></dt> 
<dd>This option selects the cryptographic algorithm. The value of <b>algorithm</b> must be one of RSASHA1 (deprecated), NSEC3RSASHA1 (deprecated), RSASHA256, RSASHA512, ECDSAP256SHA256, ECDSAP384SHA384, ED25519, or ED448. <p>These values are case-insensitive. In some cases, abbreviations are supported, such as ECDSA256 for ECDSAP256SHA256 and ECDSA384 for ECDSAP384SHA384. If RSASHA1 (deprecated) is specified along with the <b>-3</b> option, then NSEC3RSASHA1 (deprecated) is used instead.</p> <p>This option is mandatory except when using the <b>-S</b> option, which copies the algorithm from the predecessory key.</p> <p>Changed in version 9.12.0: The default value RSASHA1 (deprecated) for newly generated keys was removed.</p>  </dd>
</dl><dl> 
<dt><b>-3</b></dt> 
<dd>This option uses an NSEC3-capable algorithm to generate a DNSSEC key. If this option is used with an algorithm that has both NSEC and NSEC3 versions, then the NSEC3 version is used; for example, <b>dnssec-keygen -3a RSASHA1</b> specifies the NSEC3RSASHA1 (deprecated) algorithm.</dd>
</dl><dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the cryptographic hardware to use. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-l label</b></dt> 
<dd>This option specifies the label for a key pair in the crypto hardware. <p>When BIND 9 is built with OpenSSL-based PKCS#11 support, the label is an arbitrary string that identifies a particular key. It may be preceded by an optional OpenSSL engine name, followed by a colon, as in <b>pkcs11:keylabel</b>.</p> </dd>
</dl><dl> 
<dt><b>-n nametype</b></dt> 
<dd>This option specifies the owner type of the key. The value of <b>nametype</b> must either be ZONE (for a DNSSEC zone key (KEY/DNSKEY)), HOST or ENTITY (for a key associated with a host (KEY)), USER (for a key associated with a user (KEY)), or OTHER (DNSKEY). These values are case-insensitive.</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>This option enables compatibility mode, which generates an old-style key, without any metadata. By default, <b>dnssec-keyfromlabel</b> includes the key's creation date in the metadata stored with the private key; other dates may be set there as well, including publication date, activation date, etc. Keys that include this data may be incompatible with older versions of BIND; the <b>-C</b> option suppresses them.</dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option indicates that the DNS record containing the key should have the specified class. If not specified, class IN is used.</dd>
</dl><dl> 
<dt><b>-f flag</b></dt> 
<dd>This option sets the specified flag in the <b>flag</b> field of the KEY/DNSKEY record. The only recognized flags are KSK (Key-Signing Key) and REVOKE.</dd>
</dl><dl> 
<dt><b>-G</b></dt> 
<dd>This option generates a key, but does not publish it or sign with it. This option is incompatible with <b>-P</b> and <b>-A</b>.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints a short summary of the options and arguments to <b>dnssec-keyfromlabel</b>.</dd>
</dl><dl> 
<dt><b>-K directory</b></dt> 
<dd>This option sets the directory in which the key files are to be written.</dd>
</dl><dl> 
<dt><b>-k</b></dt> 
<dd>This option generates KEY records rather than DNSKEY records.</dd>
</dl><dl> 
<dt><b>-L ttl</b></dt> 
<dd>This option sets the default TTL to use for this key when it is converted into a DNSKEY RR. This is the TTL used when the key is imported into a zone, unless there was already a DNSKEY RRset in place, in which case the existing TTL would take precedence. Setting the default TTL to <b>0</b> or <b>none</b> removes it.</dd>
</dl><dl> 
<dt><b>-M tag_min:tag_max</b></dt> 
<dd>This option sets the range of key tag values that <b>dnssec-keyfromlabel</b> will accept. If the key tag of the new key or the key tag of the revoked version of the new key is outside this range, the new key will be rejected. This is designed to be used when generating keys in a multi-signer scenario, where each operator is given a range of key tags to prevent collisions among different operators. The valid values for <b>tag_min</b> and <b>tag_max</b> are [0..65535]. The default allows all key tag values to be accepted.</dd>
</dl><dl> 
<dt><b>-p protocol</b></dt> 
<dd>This option sets the protocol value for the key. The protocol is a number between 0 and 255. The default is 3 (DNSSEC). Other possible values for this argument are listed in <b>RFC 2535</b> &lt;https://datatracker.ietf.org/doc/html/rfc2535.html&gt; and its successors.</dd>
</dl><dl> 
<dt><b>-S key</b></dt> 
<dd>This option generates a key as an explicit successor to an existing key. The name, algorithm, size, and type of the key are set to match the predecessor. The activation date of the new key is set to the inactivation date of the existing one. The publication date is set to the activation date minus the prepublication interval, which defaults to 30 days.</dd>
</dl><dl> 
<dt><b>-t type</b></dt> 
<dd>This option indicates the type of the key. <b>type</b> must be one of AUTHCONF, NOAUTHCONF, NOAUTH, or NOCONF. The default is AUTHCONF. AUTH refers to the ability to authenticate data, and CONF to the ability to encrypt data.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-y</b></dt> 
<dd>This option allows DNSSEC key files to be generated even if the key ID would collide with that of an existing key, in the event of either key being revoked. (This is only safe to enable if <b>RFC 5011</b> &lt;https://datatracker.ietf.org/doc/html/rfc5011.html&gt; trust anchor maintenance is not used with either of the keys involved.)</dd>
</dl><h2>TIMING OPTIONS</h2>
<p>Dates can be expressed in the format YYYYMMDD or YYYYMMDDHHMMSS (which is the format used inside key files), or 'Day Mon DD HH:MM:SS YYYY' (as printed by <b>dnssec-settime -p</b>), or UNIX epoch time (as printed by <b>dnssec-settime -up</b>), or the literal <b>now</b>.</p>
<p>The argument can be followed by <b>+</b> or <b>-</b> and an offset from the given time. The literal <b>now</b> can be omitted before an offset. The offset can be followed by one of the suffixes <b>y</b>, <b>mo</b>, <b>w</b>, <b>d</b>, <b>h</b>, or <b>mi</b>, so that it is computed in years (defined as 365 24-hour days, ignoring leap years), months (defined as 30 24-hour days), weeks, days, hours, or minutes, respectively. Without a suffix, the offset is computed in seconds.</p>
<p>To explicitly prevent a date from being set, use <b>none</b>, <b>never</b>, or <b>unset</b>.</p>
<p>All these formats are case-insensitive.</p> <dl> 
<dt><b>-P date/offset</b></dt> 
<dd>This option sets the date on which a key is to be published to the zone. After that date, the key is included in the zone but is not used to sign it. If not set, and if the <b>-G</b> option has not been used, the default is the current date.</dd>
</dl> <dl> 
<dt><b>sync date/offset</b></dt> 
<dd>This option sets the date on which CDS and CDNSKEY records that match this key are to be published to the zone.</dd>
</dl>
<dl> 
<dt><b>-A date/offset</b></dt> 
<dd>This option sets the date on which the key is to be activated. After that date, the key is included in the zone and used to sign it. If not set, and if the <b>-G</b> option has not been used, the default is the current date.</dd>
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
</dl><h2>GENERATED KEY FILES</h2>
<p>When <b>dnssec-keyfromlabel</b> completes successfully, it prints a string of the form <b>Knnnn.+aaa+iiiii</b> to the standard output. This is an identification string for the key files it has generated.</p> <ul> <li><b>nnnn</b> is the key name.</li> <li><b>aaa</b> is the numeric representation of the algorithm.</li> <li><b>iiiii</b> is the key identifier (or footprint).</li>
</ul><p><b>dnssec-keyfromlabel</b> creates two files, with names based on the printed string. <b>Knnnn.+aaa+iiiii.key</b> contains the public key, and <b>Knnnn.+aaa+iiiii.private</b> contains the private key.</p>
<p>The <b>.key</b> file contains a DNS KEY record that can be inserted into a zone file (directly or with an $INCLUDE statement).</p>
<p>The <b>.private</b> file contains algorithm-specific fields. For obvious security reasons, this file does not have general read permission.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b>, <b><a href="/docs/linux/man/8-dnssec-signzone/">dnssec-signzone</a>(8)</b>, BIND 9 Administrator Reference Manual, <b>RFC 4034</b> &lt;https://datatracker.ietf.org/doc/html/rfc4034.html&gt;, <b>RFC 7512</b> &lt;https://datatracker.ietf.org/doc/html/rfc7512.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
