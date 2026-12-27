---

title: "ldns_dnssec_data_chain_deep_free(3)"
name: "ldns_dnssec_data_chain_deep_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_data_chain_deep_free/"
description: "ldns_dnssec_data_chain_new, ldns_dnssec_data_chain_free, ldns_dnssec_data_chain_deep_free, ldns_dnssec_build_data_chain, ldns_dnssec_data_chain_print – ldns_chain creation, destruction and printing"
---

<p>ldns_dnssec_data_chain_new, ldns_dnssec_data_chain_free, ldns_dnssec_data_chain_deep_free, ldns_dnssec_build_data_chain, ldns_dnssec_data_chain_print – ldns_chain creation, destruction and printing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_data_chain* ldns_dnssec_data_chain_new(void);
void ldns_dnssec_data_chain_free(ldns_dnssec_data_chain *chain);
void ldns_dnssec_data_chain_deep_free(ldns_dnssec_data_chain *chain);
ldns_dnssec_data_chain* ldns_dnssec_build_data_chain(ldns_resolver *res, const uint16_t qflags, const ldns_rr_list *data_set, const ldns_pkt *pkt, ldns_rr *orig_rr);
void ldns_dnssec_data_chain_print(FILE *out, const ldns_dnssec_data_chain *chain);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_data_chain_new</i>() Creates a new dnssec_chain structure <br/> Returns ldns_dnssec_data_chain *</p>
<p><i>ldns_dnssec_data_chain_free</i>() Frees a dnssec_data_chain structure</p>
<p><b>*chain</b>: The chain to free</p>
<p><i>ldns_dnssec_data_chain_deep_free</i>() Frees a dnssec_data_chain structure, and all data contained therein</p>
<p><b>*chain</b>: The dnssec_data_chain to free</p>
<p><i>ldns_dnssec_build_data_chain</i>() Build an ldns_dnssec_data_chain, which contains all DNSSEC data that is needed to derive the trust tree later</p>
<p>The data_set will be cloned</p>
<p><b>*res</b>: resolver structure for further needed queries <br/> <b>qflags</b>: resolution flags <br/> <b>*data_set</b>: The original rrset where the chain ends <br/> <b>*pkt</b>: optional, can contain the original packet (and hence the sigs and maybe the key) <br/> <b>*orig_rr</b>: The original Resource Record</p>
<p>Returns the DNSSEC data chain</p>
<p><i>ldns_dnssec_data_chain_print</i>() Prints the dnssec_data_chain to the given file stream</p>
<p><b>*out</b>: The file stream to print to <br/> <b>*chain</b>: The dnssec_data_chain to print</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_data_chain</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
