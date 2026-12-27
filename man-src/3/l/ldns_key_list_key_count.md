---

title: "ldns_key_list_key_count(3)"
name: "ldns_key_list_key_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_list_key_count/"
description: "ldns_key_list_key_count, ldns_key_list_key, ldns_key_rsa_key, ldns_key_dsa_key, ldns_key_algorithm, ldns_key_hmac_key, ldns_key_origttl, ldns_key_inception, ldns_key_expiration, ldns_key_keytag, ldns_key_pubkey_owner, ldns_key_flags – read ldns_keys"
---

<p>ldns_key_list_key_count, ldns_key_list_key, ldns_key_rsa_key, ldns_key_dsa_key, ldns_key_algorithm, ldns_key_hmac_key, ldns_key_origttl, ldns_key_inception, ldns_key_expiration, ldns_key_keytag, ldns_key_pubkey_owner, ldns_key_flags - read ldns_keys</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
size_t ldns_key_list_key_count(const ldns_key_list *key_list);
ldns_key* ldns_key_list_key(const ldns_key_list *key, size_t nr);
RSA* ldns_key_rsa_key(const ldns_key *k);
DSA* ldns_key_dsa_key(const ldns_key *k);
ldns_signing_algorithm ldns_key_algorithm(const ldns_key *k);
unsigned char* ldns_key_hmac_key(const ldns_key *k);
uint32_t ldns_key_origttl(const ldns_key *k);
uint32_t ldns_key_inception(const ldns_key *k);
uint32_t ldns_key_expiration(const ldns_key *k);
uint16_t ldns_key_keytag(const ldns_key *k);
ldns_rdf* ldns_key_pubkey_owner(const ldns_key *k);
uint16_t ldns_key_flags(const ldns_key *k);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_list_key_count</i>() returns the number of keys in the key list <br/> <b>key_list</b>: the key_list <br/> Returns the numbers of keys in the list</p>
<p><i>ldns_key_list_key</i>() returns a pointer to the key in the list at the given position <br/> <b>key</b>: the key <br/> <b>nr</b>: the position in the list <br/> Returns the key</p>
<p><i>ldns_key_rsa_key</i>() returns the (openssl) RSA struct contained in the key <br/> <b>k</b>: the key to look in <br/> Returns the RSA * structure in the key</p>
<p><i>ldns_key_dsa_key</i>() returns the (openssl) DSA struct contained in the key</p>
<p><i>ldns_key_algorithm</i>() return the signing alg of the key <br/> <b>k</b>: the key <br/> Returns the algorithm</p>
<p><i>ldns_key_hmac_key</i>() return the hmac key data <br/> <b>k</b>: the key <br/> Returns the hmac key data</p>
<p><i>ldns_key_origttl</i>() return the original ttl of the key <br/> <b>k</b>: the key <br/> Returns the original ttl</p>
<p><i>ldns_key_inception</i>() return the key's inception date <br/> <b>k</b>: the key <br/> Returns the inception date</p>
<p><i>ldns_key_expiration</i>() return the key's expiration date <br/> <b>k</b>: the key <br/> Returns the expiration date</p>
<p><i>ldns_key_keytag</i>() return the keytag <br/> <b>k</b>: the key <br/> Returns the keytag</p>
<p><i>ldns_key_pubkey_owner</i>() return the public key's owner <br/> <b>k</b>: the key <br/> Returns the owner</p>
<p><i>ldns_key_flags</i>() return the flag of the key <br/> <b>k</b>: the key <br/> Returns the flag</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
