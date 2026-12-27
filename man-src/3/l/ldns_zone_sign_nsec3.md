---
title: "ldns_zone_sign_nsec3(3)"
name: "ldns_zone_sign_nsec3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_zone_sign_nsec3/"
description: "ldns_zone_sign, ldns_zone_sign_nsec3 – dnssec sign a zone"
---

<p>ldns_zone_sign, ldns_zone_sign_nsec3 – dnssec sign a zone</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_zone* ldns_zone_sign(const ldns_zone *zone, ldns_key_list *key_list);
ldns_zone* ldns_zone_sign_nsec3(ldns_zone *zone, ldns_key_list *key_list, uint8_t algorithm, uint8_t flags, uint16_t iterations, uint8_t salt_length, uint8_t *salt);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_zone_sign</i>() Signs the zone, and returns a newly allocated signed zone <br/> <b>zone</b>: the zone to sign <br/> <b>key_list</b>: list of keys to sign with <br/> Returns signed zone</p>
<p><i>ldns_zone_sign_nsec3</i>() Signs the zone with NSEC3, and returns a newly allocated signed zone <br/> <b>zone</b>: the zone to sign <br/> <b>key_list</b>: list of keys to sign with <br/> <b>algorithm</b>: the NSEC3 hashing algorithm to use <br/> <b>flags</b>: NSEC3 flags <br/> <b>iterations</b>: the number of NSEC3 hash iterations to use <br/> <b>salt_length</b>: the length (in octets) of the NSEC3 salt <br/> <b>salt</b>: the NSEC3 salt data <br/> Returns signed zone</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
