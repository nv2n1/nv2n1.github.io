---

title: "ldns_str2period(3)"
name: "ldns_str2period"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_str2period/"
description: "ldns_str2period – converts a ttl value (like 5d2h) to a long"
---

<p>ldns_str2period – converts a ttl value (like 5d2h) to a long</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
uint32_t ldns_str2period(const char *nptr, const char **endptr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_str2period</i>() converts a ttl value (like 5d2h) to a long. <br/> <b>nptr</b>: the start of the string <br/> <b>endptr</b>: points to the last char in case of error <br/> Returns the convert duration value</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
