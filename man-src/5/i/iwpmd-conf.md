---
title: "iwpmd.conf(5)"
name: "iwpmd-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-iwpmd-conf/"
description: "iwpmd.conf – iWARP port mapper config file."
---

<p>iwpmd.conf – iWARP port mapper config file.</p> <h2>SYNOPSIS</h2>
<pre><code>iwpmd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The iwpmd.conf file provides configuration parameters for iwpmd. Parameters are in the form: param=value, and one per line. Parameters include:</p>
<p>nl_sock_rbuf_size - The socket buffer size of the netlink socket used to communicate with the kernel port map client. The default is 400MB.</p> <h2>EXAMPLES</h2>
<p>nl_sock_rbuf_size=419430400</p> <h2>FILES</h2>
<p>/etc/iwpmd.conf</p> <h2>SEE ALSO</h2>
<p>iwpmd(8)</p>
