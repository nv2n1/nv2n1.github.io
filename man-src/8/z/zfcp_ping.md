---
title: "zfcp_ping(8)"
name: "zfcp_ping"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfcp_ping/"
description: "zfcp_ping – send a FPNG request to a remote SAN port"
---

<p>zfcp_ping – send a FPNG request to a remote SAN port</p>
 <h2>SYNOPSIS</h2>
<pre><code>zfcp_ping [-vdh] [-c &lt;count&gt;] [-t &lt;token&gt;] [-a &lt;busid|fc_host|S_ID|WWPN&gt;] &lt;WWPN|D_ID&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>zfcp_ping</b> is primarily used to verify the existence and availability of a node port. The node port doesn't need to be attached to the local environment because the request is not sent by the local adapter. This task is deferred to the management server of the storage area network, therefore it is possible to receive an answer from the designated target without being able to locally connect to the node port. A reason for this could be zoning (local adapter and destination are not joining a zone).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a &lt;adapter&gt;</b></dt> 
<dd>source adapter specified by busid, fc_host, S_ID or WWPN.</dd> 
<dt><b>-c &lt;number&gt;</b></dt> 
<dd>number of ping requests to send.</dd> 
<dt><b>-t &lt;token&gt;</b></dt> 
<dd>token to be send by ping request.</dd> 
<dt><b>-v</b></dt> 
<dd>Generate verbose output.</dd> 
<dt><b>-d</b></dt> 
<dd>provide some debug output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message and exit.   </dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>zfcp_ping -t97 0x50050763030b0562</dt> 
<dd>Send a FPNG request to the port with the WWPN 0x50050763030b0562 and use the token 97 as the initial value.</dd>
</dl>
