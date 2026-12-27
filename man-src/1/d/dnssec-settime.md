---
title: "dnssec-settime(1)"
name: "dnssec-settime"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-settime/"
description: "dnssec-settime – set the key timing metadata for a DNSSEC key"
---

<p>dnssec-settime – set the key timing metadata for a DNSSEC key</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-settime [-f] [-K directory] [-L ttl] [-P date/offset] [-P ds date/offset] [-P sync date/offset] [-A date/offset] [-R date/offset] [-I date/offset] [-D date/offset] [-D ds date/offset] [-D sync date/offset] [-S key] [-i interval] [-h] [-V] [-v level] [-E engine] {keyfile} [-s] [-g state] [-d state date/offset] [-k state date/offset] [-r state date/offset] [-z state date/offset]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnssec-settime</b> reads a DNSSEC private key file and sets the key timing metadata as specified by the <b>-P</b>, <b>-A</b>, <b>-R</b>, <b>-I</b>, and <b>-D</b> options. The metadata can then be used by <b>dnssec-signzone</b> or other signing software to determine when a key is to be published, whether it should be used for signing a zone, etc.</p>
<p>If none of these options is set on the command line, <b>dnssec-settime</b> simply prints the key timing metadata already stored in the key.</p>
<p>When key metadata fields are changed, both files of a key pair (<b>Knnnn.+aaa+iiiii.key</b> and <b>Knnnn.+aaa+iiiii.private</b>) are regenerated.</p>
<p>Metadata fields are stored in the private file. A human-readable description of the metadata is also placed in comments in the key file. The private file's permissions are always set to be inaccessible to anyone other than the owner (mode 0600).</p>
<p>When working with state files, it is possible to update the timing metadata in those files as well with <b>-s</b>. With this option, it is also possible to update key states with <b>-d</b> (DS), <b>-k</b> (DNSKEY), <b>-r</b> (RRSIG of KSK), or <b>-z</b> (RRSIG of ZSK). Allowed states are HIDDEN, RUMOURED, OMNIPRESENT, and UNRETENTIVE.</p>
<p>The goal state of the key can also be set with <b>-g</b>. This should be either HIDDEN or OMNIPRESENT, representing whether the key should be removed from the zone or published.</p>
<p>It is NOT RECOMMENDED to manipulate state files manually, except for testing purposes.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-f</b></dt> 
<dd>This option forces an update of an old-format key with no metadata fields. Without this option, <b>dnssec-settime</b> fails when attempting to update a legacy key. With this option, the key is recreated in the new format, but with the original key data retained. The key's creation date is set to the present time. If no other values are specified, then the key's publication and activation dates are also set to the present time.</dd>
</dl><dl> 
<dt><b>-K directory</b></dt> 
<dd>This option sets the directory in which the key files are to reside.</dd>
</dl><dl> 
<dt><b>-L ttl</b></dt> 
<dd>This option sets the default TTL to use for this key when it is converted into a DNSKEY RR. This is the TTL used when the key is imported into a zone, unless there was already a DNSKEY RRset in place, in which case the existing TTL takes precedence. If this value is not set and there is no existing DNSKEY RRset, the TTL defaults to the SOA TTL. Setting the default TTL to <b>0</b> or <b>none</b> removes it from the key.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option emits a usage message and exits.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level.</dd>
</dl><dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the cryptographic hardware to use, when applicable. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><h2>TIMING OPTIONS</h2>
<p>Dates can be expressed in the format YYYYMMDD or YYYYMMDDHHMMSS (which is the format used inside key files), or 'Day Mon DD HH:MM:SS YYYY' (as printed by <b>dnssec-settime -p</b>), or UNIX epoch time (as printed by <b>dnssec-settime -up</b>), or the literal <b>now</b>.</p>
<p>The argument can be followed by <b>+</b> or <b>-</b> and an offset from the given time. The literal <b>now</b> can be omitted before an offset. The offset can be followed by one of the suffixes <b>y</b>, <b>mo</b>, <b>w</b>, <b>d</b>, <b>h</b>, or <b>mi</b>, so that it is computed in years (defined as 365 24-hour days, ignoring leap years), months (defined as 30 24-hour days), weeks, days, hours, or minutes, respectively. Without a suffix, the offset is computed in seconds.</p>
<p>To unset a date, use <b>none</b>, <b>never</b>, or <b>unset</b>.</p>
<p>All these formats are case-insensitive.</p> <dl> 
<dt><b>-P date/offset</b></dt> 
<dd>This option sets the date on which a key is to be published to the zone. After that date, the key is included in the zone but is not used to sign it.</dd>
</dl> <dl> 
<dt><b>ds date/offset</b></dt> 
<dd>This option sets the date on which DS records that match this key have been seen in the parent zone.</dd>
</dl>

<dl> 
<dt><b>sync date/offset</b></dt> 
<dd>This option sets the date on which CDS and CDNSKEY records that match this key are to be published to the zone.</dd>
</dl>
<dl> 
<dt><b>-A date/offset</b></dt> 
<dd>This option sets the date on which the key is to be activated. After that date, the key is included in the zone and used to sign it.</dd>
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
<dt><b>ds date/offset</b></dt> 
<dd>This option sets the date on which the DS records that match this key have been seen removed from the parent zone.</dd>
</dl>

<dl> 
<dt><b>sync date/offset</b></dt> 
<dd>This option sets the date on which the CDS and CDNSKEY records that match this key are to be deleted.</dd>
</dl>
<dl> 
<dt><b>-S predecessor key</b></dt> 
<dd>This option selects a key for which the key being modified is an explicit successor. The name, algorithm, size, and type of the predecessor key must exactly match those of the key being modified. The activation date of the successor key is set to the inactivation date of the predecessor. The publication date is set to the activation date minus the prepublication interval, which defaults to 30 days.</dd>
</dl><dl> 
<dt><b>-i interval</b></dt> 
<dd>This option sets the prepublication interval for a key. If set, then the publication and activation dates must be separated by at least this much time. If the activation date is specified but the publication date is not, the publication date defaults to this much time before the activation date; conversely, if the publication date is specified but not the activation date, activation is set to this much time after publication. <p>If the key is being created as an explicit successor to another key, then the default prepublication interval is 30 days; otherwise it is zero.</p> <p>As with date offsets, if the argument is followed by one of the suffixes <b>y</b>, <b>mo</b>, <b>w</b>, <b>d</b>, <b>h</b>, or <b>mi</b>, the interval is measured in years, months, weeks, days, hours, or minutes, respectively. Without a suffix, the interval is measured in seconds.</p> </dd>
</dl><h2>KEY STATE OPTIONS</h2>
<p>To test dnssec-policy it may be necessary to construct keys with artificial state information; these options are used by the testing framework for that purpose, but should never be used in production.</p>
<p>Known key states are HIDDEN, RUMOURED, OMNIPRESENT, and UNRETENTIVE.</p> <dl> 
<dt><b>-s</b></dt> 
<dd>This option indicates that when setting key timing data, the state file should also be updated.</dd>
</dl><dl> 
<dt><b>-g state</b></dt> 
<dd>This option sets the goal state for this key. Must be HIDDEN or OMNIPRESENT.</dd>
</dl><dl> 
<dt><b>-d state date/offset</b></dt> 
<dd>This option sets the DS state for this key as of the specified date, offset from the current date.</dd>
</dl><dl> 
<dt><b>-k state date/offset</b></dt> 
<dd>This option sets the DNSKEY state for this key as of the specified date, offset from the current date.</dd>
</dl><dl> 
<dt><b>-r state date/offset</b></dt> 
<dd>This option sets the RRSIG (KSK) state for this key as of the specified date, offset from the current date.</dd>
</dl><dl> 
<dt><b>-z state date/offset</b></dt> 
<dd>This option sets the RRSIG (ZSK) state for this key as of the specified date, offset from the current date.</dd>
</dl><h2>PRINTING OPTIONS</h2>
<p><b>dnssec-settime</b> can also be used to print the timing metadata associated with a key.</p> <dl> 
<dt><b>-u</b></dt> 
<dd>This option indicates that times should be printed in Unix epoch format.</dd>
</dl><dl> 
<dt><b>-p C/P/Pds/Psync/A/R/I/D/Dds/Dsync/all</b></dt> 
<dd>This option prints a specific metadata value or set of metadata values. The <b>-p</b> option may be followed by one or more of the following letters or strings to indicate which value or values to print: <b>C</b> for the creation date, <b>P</b> for the publication date, <b>Pds` for the DS publication</b> <b>date, ``Psync</b> for the CDS and CDNSKEY publication date, <b>A</b> for the activation date, <b>R</b> for the revocation date, <b>I</b> for the inactivation date, <b>D</b> for the deletion date, <b>Dds</b> for the DS deletion date, and <b>Dsync</b> for the CDS and CDNSKEY deletion date. To print all of the metadata, use <b>all</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b>, <b><a href="/docs/linux/man/8-dnssec-signzone/">dnssec-signzone</a>(8)</b>, BIND 9 Administrator Reference Manual, <b>RFC 5011</b> &lt;https://datatracker.ietf.org/doc/html/rfc5011.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
