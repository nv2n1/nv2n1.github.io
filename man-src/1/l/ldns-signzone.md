---

title: "ldns-signzone(1)"
name: "ldns-signzone"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-signzone/"
description: "ldns-signzone – sign a zonefile with DNSSEC data"
---

<p>ldns-signzone – sign a zonefile with DNSSEC data</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-signzone [ OPTIONS ] ZONEFILE KEY [KEY [KEY] ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-signzone</b> is used to generate a DNSSEC signed zone. When run it will create a new zonefile that contains RRSIG and NSEC(3) resource records, as specified in RFC 4033, RFC 4034 and RFC 4035.</p>
<p>Keys must be specified by their base name (i.e. without .private). If the DNSKEY that belongs to the key in the .private file is not present in the zone, it will be read from the file &lt;base name&gt;.key. If that file does not exist, the DNSKEY value will be generated from the private key.</p>
<p>Multiple keys can be specified. Key Signing Keys are used as such when they are either already present in the zone, or specified in a .key file, and have the SEP bit set.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Augments the zone and the RR's with extra comment texts for a more readable layout, easier to debug. DS records will have a bubblebabble version of the data in the comment text, NSEC3 records will have the unhashed owner names in the comment text. <p>Without this option, only DNSKEY RR's will have their Key Tag annotated in the comment text.</p>  </dd> 
<dt><b>-d</b></dt> 
<dd>Do not add DNSKEY resource records for used keys to the signed zone.  </dd> 
<dt><b>-e</b> <i>date</i></dt> 
<dd>Set expiration date of the signatures to this date, the format can be YYYYMMDD[hhmmss], or a timestamp.  </dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Use this file to store the signed zone in (default &lt;originalfile&gt;.signed)  </dd> 
<dt><b>-i</b> <i>date</i></dt> 
<dd>Set inception date of the signatures to this date, the format can be YYYYMMDD[hhmmss], or a timestamp.  </dd> 
<dt><b>-o</b> <i>origin</i></dt> 
<dd>Use this as the origin of the zone  </dd> 
<dt><b>-u</b></dt> 
<dd>set SOA serial to the number of seconds since 1-1-1970  </dd> 
<dt><b>-v</b></dt> 
<dd>Print the version and exit  </dd> 
<dt><b>-z</b> <i>[scheme:]hash</i></dt> 
<dd>Calculate the zone's digest and add those as ZONEMD RRs. The (optional) `scheme' must be `simple` (or 1) and `hash' should be `sha384' (or 1) or `sha512' (or 2). This option can be given more than once.  </dd> 
<dt><b>-Z</b></dt> 
<dd>Allow ZONEMDs to be added without signing  </dd> 
<dt><b>-A</b></dt> 
<dd>Sign the DNSKEY record with all keys. By default it is signed with a minimal number of keys, to keep the response size for the DNSKEY query small, and only the SEP keys that are passed are used. If there are no SEP keys, the DNSKEY RRset is signed with the non-SEP keys. This option turns off the default and all keys are used to sign the DNSKEY RRset.  </dd> 
<dt><b>-U</b></dt> 
<dd>Sign with every unique algorithm in the provided keys. The DNSKEY set is signed with all the SEP keys, plus all the non-SEP keys that have an algorithm that was not present in the SEP key set.  </dd> 
<dt><b>-E</b> <i>name</i></dt> 
<dd>Use the EVP cryptographic engine with the given name for signing. This can have some extra options; see ENGINE OPTIONS for more information.  </dd> 
<dt><b>-K</b> <i>algorithm-id,key-id</i></dt> 
<dd> <p>Use the key `key-id' as the signing key for algorithm `algorithm-id' as a Key Signing Key (KSK). This option is used when you use an OpenSSL engine, see ENGINE OPTIONS for more information.</p>  </dd> 
<dt><b>-k</b> <i>algorithm-id,key-id</i></dt> 
<dd>Use the key `key-id' as the signing key for algorithm `algorithm-id' as a Zone Signing Key (ZSK). This option is used when you use an OpenSSL engine, see ENGINE OPTIONS for more information.  </dd> 
<dt><b>-n</b></dt> 
<dd>Use NSEC3 instead of NSEC.  </dd> 
<dt>If you use NSEC3, you can specify the following extra options:</dt> 
 
<dt><b>-a</b> <i>algorithm</i></dt> 
<dd>Algorithm used to create the hashed NSEC3 owner names  </dd> 
<dt><b>-p</b></dt> 
<dd>Opt-out. All NSEC3 records in the zone will have the Opt-out flag set. After signing, you can add insecure delegations to the signed zone.  </dd> 
<dt><b>-s</b> <i>string</i></dt> 
<dd>Salt  </dd> 
<dt><b>-t</b> <i>number</i></dt> 
<dd>Number of hash iterations  </dd>
</dl> <h2>ENGINE OPTIONS</h2>
<p>You can modify the possible engines, if supported, by setting an OpenSSL configuration file. This is done through the environment variable OPENSSL_CONF.</p>
<p>The key options (-k and -K) work as follows: you specify a DNSSEC algorithm (using its symbolic name, for instance, RSASHA256 or its numeric identifier, for instance, 8), followed by a comma and a key identifier (white space is not allowed between the algorithm and the comma and between the comma and the key identifier).</p>
<p>The key identifier can be any of the following:</p>
<p> <br/> &lt;id&gt; <br/> &lt;slot&gt;:&lt;id&gt; <br/> id_&lt;id&gt; <br/> slot_&lt;slot&gt;-id_&lt;id&gt; <br/> label_&lt;label&gt; <br/> slot_&lt;slot&gt;-label_&lt;label&gt;</p>
<p>Where '&lt;id&gt;' is the PKCS #11 key identifier in hexadecimal notation, '&lt;label&gt;' is the PKCS #11 human-readable label, and '&lt;slot&gt;' is the slot number where the token is present.</p>
<p>More recent versions of OpenSSL engines may support the PKCS #11 URI scheme (RFC 7512), please consult your engine's documentation.</p>
<p>If not already present, a DNSKEY RR is generated from the key data, and added to the zone.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>ldns-signzone nlnetlabs.nl Knlnetlabs.nl.+005+12273</dt> 
<dd>Sign the zone in the file 'nlnetlabs.nl' with the key in the files 'Knlnetlabs.nl.+005+12273.private'. If the DNSKEY is not present in the zone, use the key in the file 'Knlnetlabs.nl.+005+12273.key'. If that is not present, generate one with default values from 'Knlnetlabs.nl.+005+12273.private'.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Written by the ldns team as an example for ldns usage. <br/> Portions of engine support by Vadim Penzin &lt;vadim@penzin.net&gt;.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
