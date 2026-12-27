---

title: "ldns_dnssec_derive_trust_tree_dnskey_rrset(3)"
name: "ldns_dnssec_derive_trust_tree_dnskey_rrset"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_derive_trust_tree_dnskey_rrset/"
description: "ldns_dnssec_trust_tree_new, ldns_dnssec_trust_tree_free, ldns_dnssec_trust_tree_depth, ldns_dnssec_derive_trust_tree, ldns_dnssec_trust_tree_contains_keys, ldns_dnssec_trust_tree_print, ldns_dnssec_trust_tree_print_sm, ldns_dnssec_trust_tree_add_parent, ldns_dnssec_derive_trust_tree_normal_rrset, ldns_dnssec_derive_trust_tree_dnskey_rrset, ldns_dnssec_derive_trust_tree_ds_rrset, ldns_dnssec_derive_trust_tree_no_sig – functions for ldns_dnssec_trust_tree"
---

<p>ldns_dnssec_trust_tree_new, ldns_dnssec_trust_tree_free, ldns_dnssec_trust_tree_depth, ldns_dnssec_derive_trust_tree, ldns_dnssec_trust_tree_contains_keys, ldns_dnssec_trust_tree_print, ldns_dnssec_trust_tree_print_sm, ldns_dnssec_trust_tree_add_parent, ldns_dnssec_derive_trust_tree_normal_rrset, ldns_dnssec_derive_trust_tree_dnskey_rrset, ldns_dnssec_derive_trust_tree_ds_rrset, ldns_dnssec_derive_trust_tree_no_sig - functions for ldns_dnssec_trust_tree</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_trust_tree* ldns_dnssec_trust_tree_new(void);
void ldns_dnssec_trust_tree_free(ldns_dnssec_trust_tree *tree);
size_t ldns_dnssec_trust_tree_depth(ldns_dnssec_trust_tree *tree);
ldns_dnssec_trust_tree* ldns_dnssec_derive_trust_tree( ldns_dnssec_data_chain *data_chain, ldns_rr *rr);
ldns_status ldns_dnssec_trust_tree_contains_keys( ldns_dnssec_trust_tree *tree, ldns_rr_list *keys);
void ldns_dnssec_trust_tree_print(FILE *out, ldns_dnssec_trust_tree *tree, size_t tabs, bool extended);
ldns_dnssec_trust_tree_print_sm();
ldns_status ldns_dnssec_trust_tree_add_parent(ldns_dnssec_trust_tree *tree, const ldns_dnssec_trust_tree *parent, const ldns_rr *parent_signature, const ldns_status parent_status);
void ldns_dnssec_derive_trust_tree_normal_rrset( ldns_dnssec_trust_tree *new_tree, ldns_dnssec_data_chain *data_chain, ldns_rr *cur_sig_rr);
void ldns_dnssec_derive_trust_tree_dnskey_rrset( ldns_dnssec_trust_tree *new_tree, ldns_dnssec_data_chain *data_chain, ldns_rr *cur_rr, ldns_rr *cur_sig_rr);
void ldns_dnssec_derive_trust_tree_ds_rrset( ldns_dnssec_trust_tree *new_tree, ldns_dnssec_data_chain *data_chain, ldns_rr *cur_rr);
void ldns_dnssec_derive_trust_tree_no_sig( ldns_dnssec_trust_tree *new_tree, ldns_dnssec_data_chain *data_chain);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_trust_tree_new</i>() Creates a new (empty) dnssec_trust_tree structure</p>
<p>Returns ldns_dnssec_trust_tree *</p>
<p><i>ldns_dnssec_trust_tree_free</i>() Frees the dnssec_trust_tree recursively</p>
<p>There is no deep free; all data in the trust tree consists of pointers to a data_chain</p>
<p><b>tree</b>: The tree to free</p>
<p><i>ldns_dnssec_trust_tree_depth</i>() returns the depth of the trust tree</p>
<p><b>tree</b>: tree to calculate the depth of <br/> Returns The depth of the tree</p>
<p><i>ldns_dnssec_derive_trust_tree</i>() Generates a dnssec_trust_tree for the given rr from the given data_chain</p>
<p>This does not clone the actual data; Don't free the data_chain before you are done with this tree</p>
<p><b>*data_chain</b>: The chain to derive the trust tree from <br/> <b>*rr</b>: The RR this tree will be about <br/> Returns ldns_dnssec_trust_tree *</p>
<p><i>ldns_dnssec_trust_tree_contains_keys</i>() Returns OK if there is a trusted path in the tree to one of the DNSKEY or DS RRs in the given list</p>
<p>\param *tree The trust tree so search \param *keys A ldns_rr_list of DNSKEY and DS rrs to look for</p>
<p>Returns LDNS_STATUS_OK if there is a trusted path to one of the keys, or the *first* error encountered if there were no paths</p>
<p><i>ldns_dnssec_trust_tree_print</i>() Prints the dnssec_trust_tree structure to the given file stream.</p>
<p>If a link status is not LDNS_STATUS_OK; the status and relevant signatures are printed too</p>
<p><b>*out</b>: The file stream to print to <br/> <b>tree</b>: The trust tree to print <br/> <b>tabs</b>: Prepend each line with tabs*2 spaces <br/> <b>extended</b>: If true, add little explanation lines to the output</p>
<p><i>ldns_dnssec_trust_tree_print_sm</i>()</p>
<p><i>ldns_dnssec_trust_tree_add_parent</i>() Adds a trust tree as a parent for the given trust tree</p>
<p><b>*tree</b>: The tree to add the parent to <br/> <b>*parent</b>: The parent tree to add <br/> <b>*parent_signature</b>: The RRSIG relevant to this parent/child connection <br/> <b>parent_status</b>: The DNSSEC status for this parent, child and RRSIG <br/> Returns LDNS_STATUS_OK if the addition succeeds, error otherwise</p>
<p><i>ldns_dnssec_derive_trust_tree_normal_rrset</i>() Sub function for derive_trust_tree that is used for a 'normal' rrset</p>
<p><b>new_tree</b>: The trust tree that we are building <br/> <b>data_chain</b>: The data chain containing the data for the trust tree <br/> <b>cur_sig_rr</b>: The currently relevant signature</p>
<p><i>ldns_dnssec_derive_trust_tree_dnskey_rrset</i>() Sub function for derive_trust_tree that is used for DNSKEY rrsets</p>
<p><b>new_tree</b>: The trust tree that we are building <br/> <b>data_chain</b>: The data chain containing the data for the trust tree <br/> <b>cur_rr</b>: The currently relevant DNSKEY RR <br/> <b>cur_sig_rr</b>: The currently relevant signature</p>
<p><i>ldns_dnssec_derive_trust_tree_ds_rrset</i>() Sub function for derive_trust_tree that is used for DS rrsets</p>
<p><b>new_tree</b>: The trust tree that we are building <br/> <b>data_chain</b>: The data chain containing the data for the trust tree <br/> <b>cur_rr</b>: The currently relevant DS RR</p>
<p><i>ldns_dnssec_derive_trust_tree_no_sig</i>() Sub function for derive_trust_tree that is used when there are no signatures</p>
<p><b>new_tree</b>: The trust tree that we are building <br/> <b>data_chain</b>: The data chain containing the data for the trust tree</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_data_chain</i>, <i>ldns_dnssec_trust_tree</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
