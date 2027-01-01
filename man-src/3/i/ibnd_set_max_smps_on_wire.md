---
title: "ibnd_set_max_smps_on_wire(3)"
name: "ibnd_set_max_smps_on_wire"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibnd_set_max_smps_on_wire/"
description: "ibnd_discover_fabric, ibnd_destroy_fabric, ibnd_debug ibnd_show_progress – initialize ibnetdiscover library."
---

<p>ibnd_discover_fabric, ibnd_destroy_fabric, ibnd_debug ibnd_show_progress – initialize ibnetdiscover library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/ibnetdisc.h&gt;
ibnd_fabric_t *ibnd_discover_fabric(struct ibmad_port *ibmad_port, int timeout_ms, ib_portid_t *from, int hops)
void ibnd_destroy_fabric(ibnd_fabric_t *fabric)
void ibnd_debug(int i)
void ibnd_show_progress(int i)
int ibnd_set_max_smps_on_wire(int i)</code></pre><h2>DESCRIPTION</h2>
<p><b>ibnd_discover_fabric()</b> Discover the fabric connected to the port specified by ibmad_port, using a timeout specified. The &quot;from&quot; and &quot;hops&quot; parameters are optional and allow one to scan part of a fabric by specifying a node &quot;from&quot; and a number of hops away from that node to scan, &quot;hops&quot;. This gives the user a &quot;sub-fabric&quot; which is &quot;centered&quot; anywhere they chose.</p>
<p>ibmad_port must be opened with at least IB_SMI_CLASS and IB_SMI_DIRECT_CLASS classes for ibnd_discover_fabric to work.</p>
<p><b>ibnd_destroy_fabric()</b> free all memory and resources associated with the fabric.</p>
<p><b>ibnd_debug()</b> Set the debug level to be printed as library operations take place.</p>
<p><b>ibnd_show_progress()</b> Indicate that the library should print debug output which shows it's progress through the fabric.</p>
<p><b>ibnd_set_max_smps_on_wire()</b> Set the number of SMP's which will be issued on the wire simultaneously.</p>
 <h2>RETURN VALUE</h2>
<p><b>ibnd_discover_fabric()</b> return NULL on failure, otherwise a valid ibnd_fabric_t object.</p>
<p><b>ibnd_destory_fabric(), ibnd_debug()</b> NONE</p>
<p><b>ibnd_set_max_smps_on_wire()</b> The previous value is returned</p>
 <h2>EXAMPLES</h2>
<p><b>Discover the entire fabric connected to device mthca0 , port 1.</b></p>
<p>	int mgmt_classes[2] = {IB_SMI_CLASS, IB_SMI_DIRECT_CLASS}; struct ibmad_port *ibmad_port = mad_rpc_open_port(ca, ca_port, mgmt_classes, 2); 	ibnd_fabric_t *fabric = ibnd_discover_fabric(ibmad_port, 100, NULL, 0); 	... 	ibnd_destroy_fabric(fabric); mad_rpc_close_port(ibmad_port);</p>
<p><b>Discover only a single node and those nodes connected to it.</b></p>
<p>	... 	str2drpath(&amp;(port_id.drpath), from, 0, 0); 	... ibnd_discover_fabric(ibmad_port, 100, &amp;port_id, 1); 	...</p> <h2>SEE ALSO</h2>
<p>	libibmad, mad_rpc_open_port</p> <h2>AUTHORS</h2>
<dl> 
<dt>Ira Weiny &lt;weiny2@llnl.gov&gt;</dt> 

</dl>
