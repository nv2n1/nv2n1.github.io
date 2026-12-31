---

title: "ibv_devinfo(1)"
name: "ibv_devinfo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibv_devinfo/"
description: "ibv_devinfo – query RDMA devices"
---

<p>ibv_devinfo – query RDMA devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>ibv_devinfo [-d device] [-i port] [-l] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>Print information about RDMA devices available for use from userspace.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--ib-dev</b>=<i>DEVICE</i></dt> 
<dd>use IB device <i>DEVICE</i> (default all devices) <p><b>-i</b>, <b>--ib-port</b>=<i>PORT</i> query port <i>PORT</i> (default all ports)</p> <p><b>-l</b>, <b>--list</b> only list names of RDMA devices</p> <p><b>-v</b>, <b>--verbose</b> print all available information about RDMA devices</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ibv_devices/">ibv_devices</a></b>(1)</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Dotan Barak</dt> 
<dd>&lt;<i>dotanba@gmail.com</i>&gt;</dd> 
<dt>Roland Dreier</dt> 
<dd>&lt;<i>rolandd@cisco.com</i>&gt;</dd>
</dl>
