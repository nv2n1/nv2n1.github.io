---

title: "ldns_key_list_set_key_count(3)"
name: "ldns_key_list_set_key_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_list_set_key_count/"
description: "ldns_key_set_algorithm, ldns_key_set_rsa_key, ldns_key_set_dsa_key, ldns_key_set_hmac_key, ldns_key_set_origttl, ldns_key_set_inception, ldns_key_set_expiration, ldns_key_set_pubkey_owner, ldns_key_set_keytag, ldns_key_set_flags, ldns_key_list_set_key_count, ldns_key_algo_supported – set ldns_key attributes"
---

<p>ldns_key_set_algorithm, ldns_key_set_rsa_key, ldns_key_set_dsa_key, ldns_key_set_hmac_key, ldns_key_set_origttl, ldns_key_set_inception, ldns_key_set_expiration, ldns_key_set_pubkey_owner, ldns_key_set_keytag, ldns_key_set_flags, ldns_key_list_set_key_count, ldns_key_algo_supported - set ldns_key attributes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_key_set_algorithm(ldns_key *k, ldns_signing_algorithm l);
void ldns_key_set_rsa_key(ldns_key *k, RSA *r);
void ldns_key_set_dsa_key(ldns_key *k, DSA *d);
void ldns_key_set_hmac_key(ldns_key *k, unsigned char *hmac);
void ldns_key_set_origttl(ldns_key *k, uint32_t t);
void ldns_key_set_inception(ldns_key *k, uint32_t i);
void ldns_key_set_expiration(ldns_key *k, uint32_t e);
void ldns_key_set_pubkey_owner(ldns_key *k, ldns_rdf *r);
void ldns_key_set_keytag(ldns_key *k, uint16_t tag);
void ldns_key_set_flags(ldns_key *k, uint16_t flags);
void ldns_key_list_set_key_count(ldns_key_list *key, size_t count);
int ldns_key_algo_supported(int algo);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_set_algorithm</i>() Set the key's algorithm <br/> <b>k</b>: the key <br/> <b>l</b>: the algorithm</p>
<p><i>ldns_key_set_rsa_key</i>() Set the key's rsa data. The rsa data should be freed by the user. <br/> <b>k</b>: the key <br/> <b>r</b>: the rsa data</p>
<p><i>ldns_key_set_dsa_key</i>() Set the key's dsa data The dsa data should be freed by the user. <br/> <b>k</b>: the key <br/> <b>d</b>: the dsa data</p>
<p><i>ldns_key_set_hmac_key</i>() Set the key's hmac data <br/> <b>k</b>: the key <br/> <b>hmac</b>: the raw key data</p>
<p><i>ldns_key_set_origttl</i>() Set the key's original ttl <br/> <b>k</b>: the key <br/> <b>t</b>: the ttl</p>
<p><i>ldns_key_set_inception</i>() Set the key's inception date (seconds after epoch) <br/> <b>k</b>: the key <br/> <b>i</b>: the inception</p>
<p><i>ldns_key_set_expiration</i>() Set the key's expiration date (seconds after epoch) <br/> <b>k</b>: the key <br/> <b>e</b>: the expiration</p>
<p><i>ldns_key_set_pubkey_owner</i>() Set the key's pubkey owner <br/> <b>k</b>: the key <br/> <b>r</b>: the owner</p>
<p><i>ldns_key_set_keytag</i>() Set the key's key tag <br/> <b>k</b>: the key <br/> <b>tag</b>: the keytag</p>
<p><i>ldns_key_set_flags</i>() Set the key's flags <br/> <b>k</b>: the key <br/> <b>flags</b>: the flags</p>
<p><i>ldns_key_list_set_key_count</i>() Set the keylist's key count to count <br/> <b>key</b>: the key <br/> <b>count</b>: the count</p>
<p><i>ldns_key_algo_supported</i>() See if a key algorithm is supported <br/> <b>algo</b>: the signing algorithm number. <br/> Returns s true if supported.</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key_push_key</i>, <i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
