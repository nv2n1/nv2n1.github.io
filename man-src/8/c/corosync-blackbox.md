---
title: "corosync-blackbox(8)"
name: "corosync-blackbox"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-blackbox/"
description: "corosync-blackbox – Dump live \"flight data\" from the corosync \"blackbox\"."
---

<p>corosync-blackbox – Dump live &quot;flight data&quot; from the corosync &quot;blackbox&quot;.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-blackbox</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-blackbox</b> Trigger corosync to write it's &quot;flight data&quot; out to file and then run <b>qb-blackbox</b> which prints it out.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Print the current &quot;flight data&quot;.</dt> 
<dd>$ corosync-blackbox <br/> Starting replay: head [74205] tail [0] <br/> rec=[1] Log Message=Corosync Cluster Engine ('1.2.1'): started and ready to provide service. <br/> [...] <br/> rec=[2607] Log Message=Delivering MCAST message with seq a to pending delivery queue <br/> rec=[2608] Log Message=downlist received left_list: 2 <br/> rec=[2609] Log Message=chosen downlist from node r(0) ip(192.168.100.11) <br/> Finishing replay: records found [2609]</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-qb-blackbox/">qb-blackbox</a></b>(8), <b><a href="/docs/linux/man/8-corosync-cmapctl/">corosync-cmapctl</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>
