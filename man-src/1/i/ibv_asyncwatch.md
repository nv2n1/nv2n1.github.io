---

title: "ibv_asyncwatch(1)"
name: "ibv_asyncwatch"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibv_asyncwatch/"
description: "ibv_asyncwatch – display asynchronous events"
---

<p>ibv_asyncwatch – display asynchronous events</p>
 <h2>SYNOPSIS</h2>
<pre><code>ibv_asyncwatch [-d device] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Display asynchronous events forwarded to userspace for an RDMA device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--ib-dev</b>=<i>DEVICE</i></dt> 
<dd>use IB device <i>DEVICE</i> (default first device found)</dd> 
<dt><b>-h</b>, <b>--help</b>=<i>DEVICE</i></dt> 
<dd>Print a help text and exit.  </dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Roland Dreier</dt> 
<dd>&lt;<i>rolandd@cisco.com</i>&gt;</dd> 
<dt>Eran Ben Elisha</dt> 
<dd>&lt;<i>eranbe@mellanox.com</i>&gt;</dd>
</dl>
