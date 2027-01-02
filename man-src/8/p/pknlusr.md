---
title: "pknlusr(8)"
name: "pknlusr"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pknlusr/"
description: "pknlusr – userspace monitor for successful xt_pknock matches"
---

<p>pknlusr – userspace monitor for successful xt_pknock matches</p> <h2>Synopsis</h2>
<pre><code>pknlusr [group-id]</code></pre><h2>Description</h2>
<p><i>xt_pknock</i> is an xtables match extension that implements so-called <i>port</i> <i>knocking</i>. It can be configured to send information about each successful match via a netlink socket to userspace. <b>pknluser</b> listens for these notifications.</p>
<p>By default, <b>pknlusr</b> listens for messages sent to netlink multicast group 1. Another group ID may be passed as a command-line argument.</p> <h2>See also</h2>
<p>xtables-addons(8)</p>
