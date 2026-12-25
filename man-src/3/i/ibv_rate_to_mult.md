---

title: "ibv_rate_to_mult(3)"
name: "ibv_rate_to_mult"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_rate_to_mult/"
description: "ibv_rate_to_mult – convert IB rate enumeration to multiplier of 2.5 Gbit/sec"
---

<p>ibv_rate_to_mult – convert IB rate enumeration to multiplier of 2.5 Gbit/sec</p>
<p>mult_to_ibv_rate - convert multiplier of 2.5 Gbit/sec to an IB rate enumeration</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_rate_to_mult(<b>enum</b> ibv_rate rate);
<b>enum</b> ibv_rate mult_to_ibv_rate(int mult);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_rate_to_mult()</b> converts the IB transmission rate enumeration <i>rate</i> to a multiple of 2.5 Gbit/sec (the base rate). For example, if <i>rate</i> is <b>IBV_RATE_5_GBPS</b>, the value 2 will be returned (5 Gbit/sec = 2 * 2.5 Gbit/sec).</p>
<p><b>mult_to_ibv_rate()</b> converts the multiplier value (of 2.5 Gbit/sec) <i>mult</i> to an IB transmission rate enumeration. For example, if <i>mult</i> is 2, the rate enumeration <b>IBV_RATE_5_GBPS</b> will be returned.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_rate_to_mult()</b> returns the multiplier of the base rate 2.5 Gbit/sec.</p>
<p><b>mult_to_ibv_rate()</b> returns the enumeration representing the IB transmission rate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
