---

title: "ldns_create_nsec(3)"
name: "ldns_create_nsec"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_create_nsec/"
description: "ldns_create_nsec – Create a NSEC record"
---

<p>ldns_create_nsec – Create a NSEC record</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr * ldns_create_nsec(ldns_rdf *cur_owner, ldns_rdf *next_owner, ldns_rr_list *rrs);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_create_nsec</i>() Create a NSEC record <br/> <b>cur_owner</b>: the current owner which should be taken as the starting point <br/> <b>next_owner</b>: the rrlist which the nsec rr should point to <br/> <b>rrs</b>: all rrs from the zone, to find all RR types of cur_owner in <br/> Returns a ldns_rr with the nsec record in it</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_sign_public</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
