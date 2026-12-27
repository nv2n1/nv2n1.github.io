---
title: "dnssec-signzone(1)"
name: "dnssec-signzone"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnssec-signzone/"
description: "dnssec-signzone – DNSSEC zone signing tool"
---

<p>dnssec-signzone – DNSSEC zone signing tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnssec-signzone [-a] [-c class] [-d directory] [-D] [-E engine] [-e end-time] [-f output-file] [-F] [-g] [-G sync-records] [-h] [-i interval] [-I input-format] [-j jitter] [-J filename] [-K directory] [-k key] [-L serial] [-M maxttl] [-N soa-serial-format] [-o origin] [-O output-format] [-P] [-Q] [-q] [-R] [-S] [-s start-time] [-T ttl] [-t] [-u] [-v level] [-V] [-X extended end-time] [-x] [-z] [-3 salt] [-H iterations] [-A] {zonefile} [key...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnssec-signzone</b> signs a zone; it generates NSEC and RRSIG records and produces a signed version of the zone. The security status of delegations from the signed zone (that is, whether the child zones are secure) is determined by the presence or absence of a <b>keyset</b> file for each child zone.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b></dt> 
<dd>This option verifies all generated signatures.</dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option specifies the DNS class of the zone.</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>This option sets compatibility mode, in which a <b>keyset-zonename</b> file is generated in addition to <b>dsset-zonename</b> when signing a zone, for use by older versions of <b>dnssec-signzone</b>.</dd>
</dl><dl> 
<dt><b>-d directory</b></dt> 
<dd>This option indicates the directory where BIND 9 should look for <b>dsset-</b> or <b>keyset-</b> files.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>This option indicates that only those record types automatically managed by <b>dnssec-signzone</b>, i.e., RRSIG, NSEC, NSEC3 and NSEC3PARAM records, should be included in the output. If smart signing (<b>-S</b>) is used, DNSKEY records are also included. The resulting file can be included in the original zone file with <b>$INCLUDE</b>. This option cannot be combined with <b>-O raw</b> or serial-number updating.</dd>
</dl><dl> 
<dt><b>-E engine</b></dt> 
<dd>This option specifies the hardware to use for cryptographic operations, such as a secure key store used for signing, when applicable. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>This options turns on FIPS (US Federal Information Processing Standards) mode if the underlying crytographic library supports running in FIPS mode.</dd>
</dl><dl> 
<dt><b>-g</b></dt> 
<dd>This option indicates that DS records for child zones should be generated from a <b>dsset-</b> or <b>keyset-</b> file. Existing DS records are removed.</dd>
</dl><dl> 
<dt><b>-G sync-records</b></dt> 
<dd>This option indicates which CDS and CDNSKEY records should be generated. <b>sync-records</b> is a comma-separated string with the following allowed items: <b>cdnskey</b>, and <b>cds:&lt;digest-type&gt;</b>, where <b>digest-type</b> is an allowed algorithm such as SHA-256 (2), or SHA-384 (4). Only works in combination with smart signing (<b>-S</b>).</dd>
</dl><dl> 
<dt><b>-J filename</b></dt> 
<dd>This option tells <b>dnssec-signzone</b> to read the journal from the given file when loading the zone file.</dd>
</dl><dl> 
<dt><b>-K directory</b></dt> 
<dd>This option specifies the directory to search for DNSSEC keys. If not specified, it defaults to the current directory.</dd>
</dl><dl> 
<dt><b>-k key</b></dt> 
<dd>This option tells BIND 9 to treat the specified key as a key-signing key, ignoring any key flags. This option may be specified multiple times.</dd>
</dl><dl> 
<dt><b>-M maxttl</b></dt> 
<dd>This option sets the maximum TTL for the signed zone. Any TTL higher than <b>maxttl</b> in the input zone is reduced to <b>maxttl</b> in the output. This provides certainty as to the largest possible TTL in the signed zone, which is useful to know when rolling keys. The maxttl is the longest possible time before signatures that have been retrieved by resolvers expire from resolver caches. Zones that are signed with this option should be configured to use a matching <b>max-zone-ttl</b> in <b>named.conf</b>. (Note: This option is incompatible with <b>-D</b>, because it modifies non-DNSSEC data in the output zone.)</dd>
</dl><dl> 
<dt><b>-s start-time</b></dt> 
<dd>This option specifies the date and time when the generated RRSIG records become valid. This can be either an absolute or relative time. An absolute start time is indicated by a number in YYYYMMDDHHMMSS notation; 20000530144500 denotes 14:45:00 UTC on May 30th, 2000. A relative start time is indicated by <b>+N</b>, which is N seconds from the current time. If no <b>start-time</b> is specified, the current time minus 1 hour (to allow for clock skew) is used.</dd>
</dl><dl> 
<dt><b>-e end-time</b></dt> 
<dd>This option specifies the date and time when the generated RRSIG records expire. As with <b>start-time</b>, an absolute time is indicated in YYYYMMDDHHMMSS notation. A time relative to the start time is indicated with <b>+N</b>, which is N seconds from the start time. A time relative to the current time is indicated with <b>now+N</b>. If no <b>end-time</b> is specified, 30 days from the start time is the default. <b>end-time</b> must be later than <b>start-time</b>.</dd>
</dl><dl> 
<dt><b>-X extended end-time</b></dt> 
<dd>This option specifies the date and time when the generated RRSIG records for the DNSKEY RRset expire. This is to be used in cases when the DNSKEY signatures need to persist longer than signatures on other records; e.g., when the private component of the KSK is kept offline and the KSK signature is to be refreshed manually. <p>As with <b>end-time</b>, an absolute time is indicated in YYYYMMDDHHMMSS notation. A time relative to the start time is indicated with <b>+N</b>, which is N seconds from the start time. A time relative to the current time is indicated with <b>now+N</b>. If no <b>extended end-time</b> is specified, the value of <b>end-time</b> is used as the default. (<b>end-time</b>, in turn, defaults to 30 days from the start time.) <b>extended end-time</b> must be later than <b>start-time</b>.</p> </dd>
</dl><dl> 
<dt><b>-f output-file</b></dt> 
<dd>This option indicates the name of the output file containing the signed zone. The default is to append <b>.signed</b> to the input filename. If <b>output-file</b> is set to <b>-</b>, then the signed zone is written to the standard output, with a default output format of <b>full</b>.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints a short summary of the options and arguments to <b>dnssec-signzone</b>.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints version information.</dd>
</dl><dl> 
<dt><b>-i interval</b></dt> 
<dd>This option indicates that, when a previously signed zone is passed as input, records may be re-signed. The <b>interval</b> option specifies the cycle interval as an offset from the current time, in seconds. If a RRSIG record expires after the cycle interval, it is retained; otherwise, it is considered to be expiring soon and it is replaced. <p>The default cycle interval is one quarter of the difference between the signature end and start times. So if neither <b>end-time</b> nor <b>start-time</b> is specified, <b>dnssec-signzone</b> generates signatures that are valid for 30 days, with a cycle interval of 7.5 days. Therefore, if any existing RRSIG records are due to expire in less than 7.5 days, they are replaced.</p> <p>Note that the calculation of cycle interval is based upon the validity period of the replacement signatures that would be generated by <b>dnssec-signzone</b>, not on the valid lifetimes of the input RRSIGs being considered for pre-expiry replacement.</p> </dd>
</dl><dl> 
<dt><b>-I input-format</b></dt> 
<dd>This option sets the format of the input zone file. Possible formats are <b>text</b> (the default), and <b>raw</b>. This option is primarily intended to be used for dynamic signed zones, so that the dumped zone file in a non-text format containing updates can be signed directly. This option is not useful for non-dynamic zones.</dd>
</dl><dl> 
<dt><b>-j jitter</b></dt> 
<dd>When signing a zone with a fixed signature lifetime, all RRSIG records issued at the time of signing expire simultaneously. If the zone is incrementally signed, i.e., a previously signed zone is passed as input to the signer, all expired signatures must be regenerated at approximately the same time. The <b>jitter</b> option specifies a jitter window that is used to randomize the signature expire time, thus spreading incremental signature regeneration over time. <p>Signature lifetime jitter also, to some extent, benefits validators and servers by spreading out cache expiration, i.e., if large numbers of RRSIGs do not expire at the same time from all caches, there is less congestion than if all validators need to refetch at around the same time.</p> </dd>
</dl><dl> 
<dt><b>-L serial</b></dt> 
<dd>When writing a signed zone to &quot;raw&quot; format, this option sets the &quot;source serial&quot; value in the header to the specified <b>serial</b> number. (This is expected to be used primarily for testing purposes.)</dd>
</dl><dl> 
<dt><b>-n ncpus</b></dt> 
<dd>This option specifies the number of threads to use. By default, one thread is started for each detected CPU.</dd>
</dl><dl> 
<dt><b>-N soa-serial-format</b></dt> 
<dd>This option sets the SOA serial number format of the signed zone. Possible formats are <b>keep</b> (the default), <b>increment</b>, <b>unixtime</b>, and <b>date</b>.</dd>
</dl> <dl> 
<dt><b>keep</b></dt> 
<dd>This format indicates that the SOA serial number should not be modified.</dd> 
<dt><b>increment</b></dt> 
<dd>This format increments the SOA serial number using <b>RFC 1982</b> &lt;https://datatracker.ietf.org/doc/html/rfc1982.html&gt; arithmetic.</dd> 
<dt><b>unixtime</b></dt> 
<dd>This format sets the SOA serial number to the number of seconds since the beginning of the Unix epoch, unless the serial number is already greater than or equal to that value, in which case it is simply incremented by one.</dd> 
<dt><b>date</b></dt> 
<dd>This format sets the SOA serial number to today's date, in YYYYMMDDNN format, unless the serial number is already greater than or equal to that value, in which case it is simply incremented by one.</dd>
</dl>
<dl> 
<dt><b>-o origin</b></dt> 
<dd>This option sets the zone origin. If not specified, the name of the zone file is assumed to be the origin.</dd>
</dl><dl> 
<dt><b>-O output-format</b></dt> 
<dd>This option sets the format of the output file containing the signed zone. Possible formats are <b>text</b> (the default), which is the standard textual representation of the zone; <b>full</b>, which is text output in a format suitable for processing by external scripts; and <b>raw</b> and <b>raw=N</b>, which store the zone in binary formats for rapid loading by <b>named</b>. <b>raw=N</b> specifies the format version of the raw zone file: if N is 0, the raw file can be read by any version of <b>named</b>; if N is 1, the file can be read by release 9.9.0 or higher. The default is 1.</dd>
</dl><dl> 
<dt><b>-P</b></dt> 
<dd>This option disables post-sign verification tests. <p>The post-sign verification tests ensure that for each algorithm in use there is at least one non-revoked self-signed KSK key, that all revoked KSK keys are self-signed, and that all records in the zone are signed by the algorithm. This option skips these tests.</p> </dd>
</dl><dl> 
<dt><b>-Q</b></dt> 
<dd>This option removes signatures from keys that are no longer active. <p>Normally, when a previously signed zone is passed as input to the signer, and a DNSKEY record has been removed and replaced with a new one, signatures from the old key that are still within their validity period are retained. This allows the zone to continue to validate with cached copies of the old DNSKEY RRset. The <b>-Q</b> option forces <b>dnssec-signzone</b> to remove signatures from keys that are no longer active. This enables ZSK rollover using the procedure described in <b>RFC 6781 Section 4.1.1.1</b> &lt;https://datatracker.ietf.org/doc/html/rfc6781.html#section-4.1.1.1&gt; (&quot;Pre-Publish Zone Signing Key Rollover&quot;).</p> </dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>This option enables quiet mode, which suppresses unnecessary output. Without this option, when <b>dnssec-signzone</b> is run it prints three pieces of information to standard output: the number of keys in use; the algorithms used to verify the zone was signed correctly and other status information; and the filename containing the signed zone. With the option that output is suppressed, leaving only the filename.</dd>
</dl><dl> 
<dt><b>-R</b></dt> 
<dd>This option removes signatures from keys that are no longer published. <p>This option is similar to <b>-Q</b>, except it forces <b>dnssec-signzone</b> to remove signatures from keys that are no longer published. This enables ZSK rollover using the procedure described in <b>RFC 6781 Section 4.1.1.2</b> &lt;https://datatracker.ietf.org/doc/html/rfc6781.html#section-4.1.1.2&gt; (&quot;Double Signature Zone Signing Key Rollover&quot;).</p> </dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>This option enables smart signing, which instructs <b>dnssec-signzone</b> to search the key repository for keys that match the zone being signed, and to include them in the zone if appropriate. <p>When a key is found, its timing metadata is examined to determine how it should be used, according to the following rules. Each successive rule takes priority over the prior ones:</p> </dd>
</dl> <p>If no timing metadata has been set for the key, the key is published in the zone and used to sign the zone.</p><p>If the key's publication date is set and is in the past, the key is published in the zone.</p>
<p>If the key's activation date is set and is in the past, the key is published (regardless of publication date) and used to sign the zone.</p>
<p>If the key's revocation date is set and is in the past, and the key is published, then the key is revoked, and the revoked key is used to sign the zone.</p>
<p>If either the key's unpublication or deletion date is set and in the past, the key is NOT published or used to sign the zone, regardless of any other metadata.</p>
<p>If the key's sync publication date is set and is in the past, synchronization records (type CDS and/or CDNSKEY) are created.</p>
<p>If the key's sync deletion date is set and is in the past, synchronization records (type CDS and/or CDNSKEY) are removed.</p>
<dl> 
<dt><b>-T ttl</b></dt> 
<dd>This option specifies a TTL to be used for new DNSKEY records imported into the zone from the key repository. If not specified, the default is the TTL value from the zone's SOA record. This option is ignored when signing without <b>-S</b>, since DNSKEY records are not imported from the key repository in that case. It is also ignored if there are any pre-existing DNSKEY records at the zone apex, in which case new records' TTL values are set to match them, or if any of the imported DNSKEY records had a default TTL value. In the event of a conflict between TTL values in imported keys, the shortest one is used.</dd>
</dl><dl> 
<dt><b>-t</b></dt> 
<dd>This option prints statistics at completion.</dd>
</dl><dl> 
<dt><b>-u</b></dt> 
<dd>This option updates the NSEC/NSEC3 chain when re-signing a previously signed zone. With this option, a zone signed with NSEC can be switched to NSEC3, or a zone signed with NSEC3 can be switched to NSEC or to NSEC3 with different parameters. Without this option, <b>dnssec-signzone</b> retains the existing chain when re-signing.</dd>
</dl><dl> 
<dt><b>-v level</b></dt> 
<dd>This option sets the debugging level.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>This option indicates that BIND 9 should only sign the DNSKEY, CDNSKEY, and CDS RRsets with key-signing keys, and should omit signatures from zone-signing keys.</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>This option indicates that BIND 9 should ignore the KSK flag on keys when determining what to sign. This causes KSK-flagged keys to sign all records, not just the DNSKEY RRset.</dd>
</dl><dl> 
<dt><b>-3 salt</b></dt> 
<dd>This option generates an NSEC3 chain with the given hex-encoded salt. A dash (-) can be used to indicate that no salt is to be used when generating the NSEC3 chain. <p><b>Note:</b></p> </dd>
</dl> <p><b>-3 -</b> is the recommended configuration. Adding salt provides no practical benefits. See <b>RFC 9276</b> &lt;https://datatracker.ietf.org/doc/html/rfc9276.html&gt;.</p><dl> 
<dt><b>-H iterations</b></dt> 
<dd>This option indicates that, when generating an NSEC3 chain, BIND 9 should use this many iterations. The default is 0. <p><b>Warning:</b></p> </dd>
</dl> <p>Values greater than 0 cause interoperability issues and also increase the risk of CPU-exhausting DoS attacks. See <b>RFC 9276</b> &lt;https://datatracker.ietf.org/doc/html/rfc9276.html&gt;.</p><dl> 
<dt><b>-A</b></dt> 
<dd>This option indicates that, when generating an NSEC3 chain, BIND 9 should set the OPTOUT flag on all NSEC3 records and should not generate NSEC3 records for insecure delegations. <p><b>Warning:</b></p> </dd>
</dl> <p>Do not use this option unless all its implications are fully understood. This option is intended only for extremely large zones (comparable to <b>com.</b>) with sparse secure delegations. See <b>RFC 9276</b> &lt;https://datatracker.ietf.org/doc/html/rfc9276.html&gt;.</p><dl> 
<dt><b>-AA</b></dt> 
<dd>This option turns the OPTOUT flag off for all records. This is useful when using the <b>-u</b> option to modify an NSEC3 chain which previously had OPTOUT set.</dd>
</dl><dl> 
<dt><b>zonefile</b></dt> 
<dd>This option sets the file containing the zone to be signed.</dd>
</dl><dl> 
<dt><b>key</b></dt> 
<dd>This option specifies which keys should be used to sign the zone. If no keys are specified, the zone is examined for DNSKEY records at the zone apex. If these records are found and there are matching private keys in the current directory, they are used for signing.</dd>
</dl><h2>EXAMPLE</h2>
<p>The following command signs the <b>example.com</b> zone with the ECDSAP256SHA256 key generated by <b>dnssec-keygen</b> (Kexample.com.+013+17247). Because the <b>-S</b> option is not being used, the zone's keys must be in the master file (<b>db.example.com</b>). This invocation looks for <b>dsset</b> files in the current directory, so that DS records can be imported from them (<b>-g</b>).</p> 
<pre>% dnssec-signzone -g -o example.com db.example.com \
Kexample.com.+013+17247
db.example.com.signed
%
</pre>
<p>In the above example, <b>dnssec-signzone</b> creates the file <b>db.example.com.signed</b>. This file should be referenced in a zone statement in the <b>named.conf</b> file.</p>
<p>This example re-signs a previously signed zone with default parameters. The private keys are assumed to be in the current directory.</p> 
<pre>% cp db.example.com.signed db.example.com
% dnssec-signzone -o example.com db.example.com
db.example.com.signed
%
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnssec-keygen/">dnssec-keygen</a>(8)</b>, BIND 9 Administrator Reference Manual, <b>RFC 4033</b> &lt;https://datatracker.ietf.org/doc/html/rfc4033.html&gt;, <b>RFC 6781</b> &lt;https://datatracker.ietf.org/doc/html/rfc6781.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
