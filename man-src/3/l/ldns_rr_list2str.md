---

title: "ldns_rr_list2str(3)"
name: "ldns_rr_list2str"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_list2str/"
description: "ldns_rr2str, ldns_pkt2str, ldns_rdf2str, ldns_rr_list2str, ldns_key2str – functions for conversions to string"
---

<p>ldns_rr2str, ldns_pkt2str, ldns_rdf2str, ldns_rr_list2str, ldns_key2str – functions for conversions to string</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
char* ldns_rr2str(const ldns_rr *rr);
char* ldns_pkt2str(const ldns_pkt *pkt);
char* ldns_rdf2str(const ldns_rdf *rdf);
char* ldns_rr_list2str(const ldns_rr_list *rr_list);
char* ldns_key2str(const ldns_key *k);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr2str</i>() Converts the data in the resource record to presentation format and returns that as a char *. Remember to free it.</p>
<p><b>rr</b>: The rdata field to convert <br/> Returns null terminated char * data, or NULL on error</p>
<p><i>ldns_pkt2str</i>() Converts the data in the DNS packet to presentation format and returns that as a char *. Remember to free it.</p>
<p><b>pkt</b>: The rdata field to convert <br/> Returns null terminated char * data, or NULL on error</p>
<p><i>ldns_rdf2str</i>() Converts the data in the rdata field to presentation format and returns that as a char *. Remember to free it.</p>
<p><b>rdf</b>: The rdata field to convert <br/> Returns null terminated char * data, or NULL on error</p>
<p><i>ldns_rr_list2str</i>() Converts a list of resource records to presentation format and returns that as a char *. Remember to free it.</p>
<p><b>rr_list</b>: the rr_list to convert to text <br/> Returns null terminated char * data, or NULL on error</p>
<p><i>ldns_key2str</i>() Converts a private key to the test presentation fmt and returns that as a char *. Remember to free it.</p>
<p><b>k</b>: the key to convert to text <br/> Returns null terminated char * data, or NULL on error</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr_print</i>, <i>ldns_rdf_print</i>, <i>ldns_pkt_print</i>, <i>ldns_rr_list_print</i>, <i>ldns_resolver_print</i>, <i>ldns_zone_print</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
