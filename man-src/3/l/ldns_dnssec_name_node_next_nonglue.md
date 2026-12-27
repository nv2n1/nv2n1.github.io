---

title: "ldns_dnssec_name_node_next_nonglue(3)"
name: "ldns_dnssec_name_node_next_nonglue"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_name_node_next_nonglue/"
description: "ldns_dnssec_zone_sign, ldns_dnssec_zone_sign_nsec3, ldns_dnssec_zone_mark_glue, ldns_dnssec_name_node_next_nonglue, ldns_dnssec_zone_create_nsecs, ldns_dnssec_remove_signatures, ldns_dnssec_zone_create_rrsigs – sign ldns_dnssec_zone"
---

<p>ldns_dnssec_zone_sign, ldns_dnssec_zone_sign_nsec3, ldns_dnssec_zone_mark_glue, ldns_dnssec_name_node_next_nonglue, ldns_dnssec_zone_create_nsecs, ldns_dnssec_remove_signatures, ldns_dnssec_zone_create_rrsigs - sign ldns_dnssec_zone</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_dnssec_zone_sign(ldns_dnssec_zone *zone, ldns_rr_list *new_rrs, ldns_key_list *key_list, int (*func)(ldns_rr *, void *), void *arg);
ldns_status ldns_dnssec_zone_sign_nsec3(ldns_dnssec_zone *zone, ldns_rr_list *new_rrs, ldns_key_list *key_list, int (*func)(ldns_rr *, void *), void *arg, uint8_t algorithm, uint8_t flags, uint16_t iterations, uint8_t salt_length, uint8_t *salt);
ldns_dnssec_zone_mark_glue();
ldns_rbnode_t* ldns_dnssec_name_node_next_nonglue(ldns_rbnode_t *node);
ldns_status ldns_dnssec_zone_create_nsecs(ldns_dnssec_zone *zone, ldns_rr_list *new_rrs);
ldns_dnssec_rrs* ldns_dnssec_remove_signatures(ldns_dnssec_rrs *signatures, ldns_key_list *key_list, int (*func)(ldns_rr *, void *), void *arg);
ldns_status ldns_dnssec_zone_create_rrsigs(ldns_dnssec_zone *zone, ldns_rr_list *new_rrs, ldns_key_list *key_list, int (*func)(ldns_rr *, void*), void *arg);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_zone_sign</i>() signs the given zone with the given keys</p>
<p><b>zone</b>: the zone to sign <br/> <b>key_list</b>: the list of keys to sign the zone with <br/> <b>new_rrs</b>: newly created resource records are added to this list, to free them later <br/> <b>func</b>: callback function that decides what to do with old signatures This function takes an ldns_rr* and an optional void *arg argument, and returns one of four values: LDNS_SIGNATURE_LEAVE_ADD_NEW: leave the signature and add a new one for the corresponding key LDNS_SIGNATURE_REMOVE_ADD_NEW: remove the signature and replace is with a new one from the same key LDNS_SIGNATURE_LEAVE_NO_ADD: leave the signature and do not add a new one with the corresponding key LDNS_SIGNATURE_REMOVE_NO_ADD: remove the signature and do not replace</p>
<p><b>arg</b>: optional argument for the callback function <br/> Returns LDNS_STATUS_OK on success, an error code otherwise</p>
<p><i>ldns_dnssec_zone_sign_nsec3</i>() signs the given zone with the given new zone, with NSEC3</p>
<p><b>zone</b>: the zone to sign <br/> <b>key_list</b>: the list of keys to sign the zone with <br/> <b>new_rrs</b>: newly created resource records are added to this list, to free them later <br/> <b>func</b>: callback function that decides what to do with old signatures <br/> <b>arg</b>: optional argument for the callback function <br/> <b>algorithm</b>: the NSEC3 hashing algorithm to use <br/> <b>flags</b>: NSEC3 flags <br/> <b>iterations</b>: the number of NSEC3 hash iterations to use <br/> <b>salt_length</b>: the length (in octets) of the NSEC3 salt <br/> <b>salt</b>: the NSEC3 salt data <br/> Returns LDNS_STATUS_OK on success, an error code otherwise</p>
<p><i>ldns_dnssec_zone_mark_glue</i>()</p>
<p><i>ldns_dnssec_name_node_next_nonglue</i>() Finds the first dnssec_name node in the rbtree that is not occluded. It *does* return names that are partially occluded.</p>
<p><b>node</b>: the first node to check <br/> Returns the first node that has not been marked as glue, or NULL if not found (TODO: make that LDNS_RBTREE_NULL?)</p>
<p><i>ldns_dnssec_zone_create_nsecs</i>() Adds NSEC records to the given dnssec_zone</p>
<p><b>zone</b>: the zone to add the records to <br/> <b>new_rrs</b>: ldns_rr's created by this function are added to this rr list, so the caller can free them later <br/> Returns LDNS_STATUS_OK on success, an error code otherwise</p>
<p><i>ldns_dnssec_remove_signatures</i>() remove signatures if callback function tells to</p>
<p><b>signatures</b>: list of signatures to check, and possibly remove, depending on the value of the callback <br/> <b>key_list</b>: these are marked to be used or not, on the return value of the callback <br/> <b>func</b>: this function is called to specify what to do with each signature (and corresponding key) <br/> <b>arg</b>: Optional argument for the callback function <br/> Returns s pointer to the new signatures rrs (the original passed to this function may have been removed)</p>
<p><i>ldns_dnssec_zone_create_rrsigs</i>() Adds signatures to the zone</p>
<p><b>zone</b>: the zone to add RRSIG Resource Records to <br/> <b>new_rrs</b>: the RRSIG RRs that are created are also added to this list, so the caller can free them later <br/> <b>key_list</b>: list of keys to sign with. <br/> <b>func</b>: Callback function to decide what keys to use and what to do with old signatures <br/> <b>arg</b>: Optional argument for the callback function <br/> Returns LDNS_STATUS_OK on success, error otherwise</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
