---

title: "mbps_to_ibv_rate(3)"
name: "mbps_to_ibv_rate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbps_to_ibv_rate/"
description: "ibv_rate_to_mbps – convert IB rate enumeration to Mbit/sec"
---

<p>ibv_rate_to_mbps – convert IB rate enumeration to Mbit/sec</p>
<p>mbps_to_ibv_rate - convert Mbit/sec to an IB rate enumeration</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_rate_to_mbps(<b>enum</b> ibv_rate rate);
<b>enum</b> ibv_rate mbps_to_ibv_rate(int mbps);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_rate_to_mbps()</b> converts the IB transmission rate enumeration <i>rate</i> to a number of Mbit/sec. For example, if <i>rate</i> is <b>IBV_RATE_5_GBPS</b>, the value 5000 will be returned (5 Gbit/sec = 5000 Mbit/sec).</p>
<p><b>mbps_to_ibv_rate()</b> converts the number of Mbit/sec <i>mult</i> to an IB transmission rate enumeration. For example, if <i>mult</i> is 5000, the rate enumeration <b>IBV_RATE_5_GBPS</b> will be returned.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_rate_to_mbps()</b> returns the number of Mbit/sec.</p>
<p><b>mbps_to_ibv_rate()</b> returns the enumeration representing the IB transmission rate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanb@dev.mellanox.co.il">dotanb@dev.mellanox.co.il</a></p>
