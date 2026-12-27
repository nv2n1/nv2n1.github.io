---

title: "ldns_rr_rrsig_set_typecovered(3)"
name: "ldns_rr_rrsig_set_typecovered"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_rrsig_set_typecovered/"
description: "ldns_rr_rrsig_typecovered, ldns_rr_rrsig_set_typecovered, ldns_rr_rrsig_algorithm, ldns_rr_rrsig_set_algorithm, ldns_rr_rrsig_labels, ldns_rr_rrsig_set_labels, ldns_rr_rrsig_origttl, ldns_rr_rrsig_set_origttl, ldns_rr_rrsig_expiration, ldns_rr_rrsig_set_expiration, ldns_rr_rrsig_inception, ldns_rr_rrsig_set_inception, ldns_rr_rrsig_keytag, ldns_rr_rrsig_set_keytag, ldns_rr_rrsig_signame, ldns_rr_rrsig_set_signame, ldns_rr_rrsig_sig, ldns_rr_rrsig_set_sig – get and set RRSIG RR rdata fields"
---

<p>ldns_rr_rrsig_typecovered, ldns_rr_rrsig_set_typecovered, ldns_rr_rrsig_algorithm, ldns_rr_rrsig_set_algorithm, ldns_rr_rrsig_labels, ldns_rr_rrsig_set_labels, ldns_rr_rrsig_origttl, ldns_rr_rrsig_set_origttl, ldns_rr_rrsig_expiration, ldns_rr_rrsig_set_expiration, ldns_rr_rrsig_inception, ldns_rr_rrsig_set_inception, ldns_rr_rrsig_keytag, ldns_rr_rrsig_set_keytag, ldns_rr_rrsig_signame, ldns_rr_rrsig_set_signame, ldns_rr_rrsig_sig, ldns_rr_rrsig_set_sig - get and set RRSIG RR rdata fields</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_rr_rrsig_typecovered(const ldns_rr *r);
bool ldns_rr_rrsig_set_typecovered(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_algorithm(const ldns_rr *r);
bool ldns_rr_rrsig_set_algorithm(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_labels(const ldns_rr *r);
bool ldns_rr_rrsig_set_labels(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_origttl(const ldns_rr *r);
bool ldns_rr_rrsig_set_origttl(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_expiration(const ldns_rr *r);
bool ldns_rr_rrsig_set_expiration(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_inception(const ldns_rr *r);
bool ldns_rr_rrsig_set_inception(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_keytag(const ldns_rr *r);
bool ldns_rr_rrsig_set_keytag(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_signame(const ldns_rr *r);
bool ldns_rr_rrsig_set_signame(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_rrsig_sig(const ldns_rr *r);
bool ldns_rr_rrsig_set_sig(ldns_rr *r, ldns_rdf *f);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_rrsig_typecovered</i>() returns the type covered of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the type covered or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_typecovered</i>() sets the typecovered of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the typecovered to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_algorithm</i>() returns the algorithm of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the algorithm or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_algorithm</i>() sets the algorithm of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the algorithm to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_labels</i>() returns the number of labels of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the number of labels or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_labels</i>() sets the number of labels of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the number of labels to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_origttl</i>() returns the original TTL of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the original TTL or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_origttl</i>() sets the original TTL of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the original TTL to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_expiration</i>() returns the expiration time of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the expiration time or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_expiration</i>() sets the expiration date of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the expiration date to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_inception</i>() returns the inception time of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the inception time or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_inception</i>() sets the inception date of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the inception date to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_keytag</i>() returns the keytag of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the keytag or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_keytag</i>() sets the keytag of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the keytag to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_signame</i>() returns the signers name of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the signers name or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_signame</i>() sets the signers name of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the signers name to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_rrsig_sig</i>() returns the signature data of a LDNS_RR_TYPE_RRSIG RR <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the signature data or NULL on failure</p>
<p><i>ldns_rr_rrsig_set_sig</i>() sets the signature data of a LDNS_RR_TYPE_RRSIG rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the signature data to set <br/> Returns true on success, false otherwise</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
