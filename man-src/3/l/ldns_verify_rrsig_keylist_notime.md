---

title: "ldns_verify_rrsig_keylist_notime(3)"
name: "ldns_verify_rrsig_keylist_notime"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_verify_rrsig_keylist_notime/"
description: "ldns_verify, ldns_verify_rrsig, ldns_verify_rrsig_keylist, ldns_verify_rrsig_keylist_notime, ldns_verify_notime – verify rrsigs"
---

<p>ldns_verify, ldns_verify_rrsig, ldns_verify_rrsig_keylist, ldns_verify_rrsig_keylist_notime, ldns_verify_notime – verify rrsigs</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_verify(ldns_rr_list *rrset, ldns_rr_list *rrsig, const ldns_rr_list *keys, ldns_rr_list *good_keys);
ldns_status ldns_verify_rrsig(ldns_rr_list *rrset, ldns_rr *rrsig, ldns_rr *key);
ldns_status ldns_verify_rrsig_keylist(ldns_rr_list *rrset, ldns_rr *rrsig, const ldns_rr_list *keys, ldns_rr_list *good_keys);
ldns_status ldns_verify_rrsig_keylist_notime(const ldns_rr_list *rrset, const ldns_rr *rrsig, const ldns_rr_list *keys, ldns_rr_list *good_keys);
ldns_status ldns_verify_notime(ldns_rr_list *rrset, ldns_rr_list *rrsig, const ldns_rr_list *keys, ldns_rr_list *good_keys);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_verify</i>() Verifies a list of signatures for one rrset.</p>
<p><b>rrset</b>: the rrset to verify <br/> <b>rrsig</b>: a list of signatures to check <br/> <b>keys</b>: a list of keys to check with <br/> <b>good_keys</b>: if this is a (initialized) list, the pointer to keys from keys that validate one of the signatures are added to it <br/> Returns status LDNS_STATUS_OK if there is at least one correct key</p>
<p><i>ldns_verify_rrsig</i>() verify an rrsig with 1 key <br/> <b>rrset</b>: the rrset <br/> <b>rrsig</b>: the rrsig to verify <br/> <b>key</b>: the key to use <br/> Returns status message whether verification succeeded.</p>
<p><i>ldns_verify_rrsig_keylist</i>() Verifies an rrsig. All keys in the keyset are tried. <br/> <b>rrset</b>: the rrset to check <br/> <b>rrsig</b>: the signature of the rrset <br/> <b>keys</b>: the keys to try <br/> <b>good_keys</b>: if this is a (initialized) list, the pointer to keys from keys that validate one of the signatures are added to it <br/> Returns a list of keys which validate the rrsig + rrset. Returns status LDNS_STATUS_OK if at least one key matched. Else an error.</p>
<p><i>ldns_verify_rrsig_keylist_notime</i>() Verifies an rrsig. All keys in the keyset are tried. Time is not checked. <br/> <b>rrset</b>: the rrset to check <br/> <b>rrsig</b>: the signature of the rrset <br/> <b>keys</b>: the keys to try <br/> <b>good_keys</b>: if this is a (initialized) list, the pointer to keys from keys that validate one of the signatures are added to it <br/> Returns a list of keys which validate the rrsig + rrset. Returns status LDNS_STATUS_OK if at least one key matched. Else an error.</p>
<p><i>ldns_verify_notime</i>() Verifies a list of signatures for one rrset, but disregard the time. Inception and Expiration are not checked.</p>
<p><b>rrset</b>: the rrset to verify <br/> <b>rrsig</b>: a list of signatures to check <br/> <b>keys</b>: a list of keys to check with <br/> <b>good_keys</b>: if this is a (initialized) list, the pointer to keys from keys that validate one of the signatures are added to it <br/> Returns status LDNS_STATUS_OK if there is at least one correct key</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_verify_rrsig_evp</i>, <i>ldns_verify_rrsig_dsa</i>, <i>ldns_verify_rrsig_rsasha1</i>, <i>ldns_verify_rrsig_rsamd5</i>, <i>ldns_sign_public</i>, <i>ldns_zone_sign</i>, <i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
