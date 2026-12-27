---

title: "ldns_rr2canonical(3)"
name: "ldns_rr2canonical"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr2canonical/"
description: "ldns_rr2canonical – canonicalize a RR"
---

<p>ldns_rr2canonical – canonicalize a RR</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_rr2canonical(ldns_rr *rr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr2canonical</i>() converts each dname in a rr to its canonical form. <br/> <b>rr</b>: the rr to work on <br/> Returns void</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
