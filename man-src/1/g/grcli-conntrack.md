---
title: "grcli-conntrack(1)"
name: "grcli-conntrack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-conntrack/"
description: "grcli-conntrack – Connection tracking."
---

<p>grcli-conntrack – Connection tracking.</p> <h2>SYNOPSIS</h2>
<p>conntrack flush</p><p>Flush all tracked connections.</p><p>conntrack config set [closed-timeout CLOSED] [new-timeout NEW] [established-udp-timeout EST_UDP] [established-tcp-timeout EST_TCP] [half-close-timeout HALF_CLOSE] [time-wait-timeout TIME_WAIT] [max MAX]</p><p>Change the connection tracking configuration.</p><p>conntrack config show</p><p>Show the current connection tracking configuration.</p><p>conntrack show</p><p>Display tracked connections.</p><h2>OPTIONS</h2>
<p><i>CLOSED</i></p>
<p>Timeout after which idle &amp; closed connections are destroyed.</p>
<p><i>NEW</i></p>
<p>Timeout after which idle &amp; new connections are destroyed.</p>
<p><i>EST_UDP</i></p>
<p>Timeout after which idle &amp; established UDP connections are destroyed.</p>
<p><i>EST_TCP</i></p>
<p>Timeout after which idle &amp; established TCP connections are destroyed.</p>
<p><i>HALF_CLOSE</i></p>
<p>Timeout after which idle &amp; half-close connections are destroyed.</p>
<p><i>TIME_WAIT</i></p>
<p>Timeout after which idle &amp; time-wait connections are destroyed.</p>
<p><i>MAX</i></p>
<p>Maximum number of tracked connections.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>
