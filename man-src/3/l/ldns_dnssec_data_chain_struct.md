---

title: "ldns_dnssec_data_chain_struct(3)"
name: "ldns_dnssec_data_chain_struct"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_data_chain_struct/"
description: "ldns_dnssec_data_chain, ldns_dnssec_data_chain_struct, ldns_dnssec_trust_tree – data structures for validation chains"
---

<p>ldns_dnssec_data_chain, ldns_dnssec_data_chain_struct, ldns_dnssec_trust_tree – data structures for validation chains</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_data_chain_struct();</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_data_chain</i> <br/> Chain structure that contains all DNSSEC data needed to <br/> verify an rrset <br/> struct ldns_dnssec_data_chain_struct <br/> { <br/> ldns_rr_list *rrset; <br/> ldns_rr_list *signatures; <br/> ldns_rr_type parent_type; <br/> ldns_dnssec_data_chain *parent; <br/> ldns_pkt_rcode packet_rcode; <br/> ldns_rr_type packet_qtype; <br/> bool packet_nodata; <br/> };</p>
<p>typedef struct ldns_dnssec_data_chain_struct ldns_dnssec_data_chain;</p>
<p><i>ldns_dnssec_data_chain_struct</i>()</p>
<p><i>ldns_dnssec_trust_tree</i> <br/> Tree structure that contains the relation of DNSSEC data, <br/> and their cryptographic status.</p>
<p>This tree is derived from a data_chain, and can be used <br/> to look whether there is a connection between an RRSET <br/> and a trusted key. The tree only contains pointers to the <br/> data_chain, and therefore one should *never* free() the <br/> data_chain when there is still a trust tree derived from <br/> that chain.</p>
<p>Example tree: <br/> key key key <br/> \ | / <br/> \ | / <br/> \ | / <br/> ds <br/> | <br/> key <br/> | <br/> key <br/> | <br/> rr</p>
<p>For each signature there is a parent; if the parent <br/> pointer is null, it couldn't be found and there was no <br/> denial; otherwise is a tree which contains either a <br/> DNSKEY, a DS, or a NSEC rr <br/> struct ldns_dnssec_trust_tree_struct <br/> { <br/> ldns_rr *rr; <br/> /* the complete rrset this rr was in */ <br/> ldns_rr_list *rrset; <br/> ldns_dnssec_trust_tree *parents[LDNS_DNSSEC_TRUST_TREE_MAX_PARENTS]; <br/> ldns_status parent_status[LDNS_DNSSEC_TRUST_TREE_MAX_PARENTS]; <br/> /** for debugging, add signatures too (you might want <br/> those if they contain errors) */ <br/> ldns_rr *parent_signature[LDNS_DNSSEC_TRUST_TREE_MAX_PARENTS]; <br/> size_t parent_count; <br/> };</p>
<p>typedef struct ldns_dnssec_trust_tree_struct ldns_dnssec_trust_tree;</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_data_chain_new</i>, <i>ldns_dnssec_trust_tree_new</i>, <i>ldns_dnssec_verify_denial</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
