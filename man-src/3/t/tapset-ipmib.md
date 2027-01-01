---
title: "tapset::ipmib(3)"
name: "tapset-ipmib"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-ipmib/"
description: "tapset::ipmib – systemtap ipmib tapset"
---

<p>tapset::ipmib – systemtap ipmib tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>ipmib_remote_addr</b></dt> 
<dd>Get the remote ip address</dd>
<dd>See <i>function::ipmib_remote_addr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib_local_addr</b></dt> 
<dd>Get the local ip address</dd>
<dd>See <i>function::ipmib_local_addr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib_tcp_remote_port</b></dt> 
<dd>Get the remote tcp port</dd>
<dd>See <i>function::ipmib_tcp_remote_port</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib_tcp_local_port</b></dt> 
<dd>Get the local tcp port</dd>
<dd>See <i>function::ipmib_tcp_local_port</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib_get_proto</b></dt> 
<dd>Get the protocol value</dd>
<dd>See <i>function::ipmib_get_proto</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.InReceives</b></dt> 
<dd>Count an arriving packet</dd>
<dd>See <i>probe::ipmib.InReceives</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.InNoRoutes</b></dt> 
<dd>Count an arriving packet with no matching socket</dd>
<dd>See <i>probe::ipmib.InNoRoutes</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.InAddrErrors</b></dt> 
<dd>Count arriving packets with an incorrect address</dd>
<dd>See <i>probe::ipmib.InAddrErrors</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.InUnknownProtos</b></dt> 
<dd>Count arriving packets with an unbound proto</dd>
<dd>See <i>probe::ipmib.InUnknownProtos</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.InDiscards</b></dt> 
<dd>Count discarded inbound packets</dd>
<dd>See <i>probe::ipmib.InDiscards</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.ForwDatagrams</b></dt> 
<dd>Count forwarded packet</dd>
<dd>See <i>probe::ipmib.ForwDatagrams</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.OutRequests</b></dt> 
<dd>Count a request to send a packet</dd>
<dd>See <i>probe::ipmib.OutRequests</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.ReasmTimeout</b></dt> 
<dd>Count Reassembly Timeouts</dd>
<dd>See <i>probe::ipmib.ReasmTimeout</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.ReasmReqds</b></dt> 
<dd>Count number of packet fragments reassembly requests</dd>
<dd>See <i>probe::ipmib.ReasmReqds</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.FragOKs</b></dt> 
<dd>Count datagram fragmented successfully</dd>
<dd>See <i>probe::ipmib.FragOKs</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ipmib.FragFails</b></dt> 
<dd>Count datagram fragmented unsuccessfully</dd>
<dd>See <i>probe::ipmib.FragFails</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::ipmib_remote_addr</i>(3stap), <i>function::ipmib_local_addr</i>(3stap), <i>function::ipmib_tcp_remote_port</i>(3stap), <i>function::ipmib_tcp_local_port</i>(3stap), <i>function::ipmib_get_proto</i>(3stap), <i>probe::ipmib.InReceives</i>(3stap), <i>probe::ipmib.InNoRoutes</i>(3stap), <i>probe::ipmib.InAddrErrors</i>(3stap), <i>probe::ipmib.InUnknownProtos</i>(3stap), <i>probe::ipmib.InDiscards</i>(3stap), <i>probe::ipmib.ForwDatagrams</i>(3stap), <i>probe::ipmib.OutRequests</i>(3stap), <i>probe::ipmib.ReasmTimeout</i>(3stap), <i>probe::ipmib.ReasmReqds</i>(3stap), <i>probe::ipmib.FragOKs</i>(3stap), <i>probe::ipmib.FragFails</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
