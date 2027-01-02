---
title: "zfcp_show(8)"
name: "zfcp_show"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfcp_show/"
description: "zfcp_show – show information about the SAN environment."
---

<p>zfcp_show – show information about the SAN environment.</p>
 <h2>SYNOPSIS</h2>
<pre><code>zfcp_show [-oOtnvcdh] [-a &lt;busid|fc_host|S_ID|WWPN&gt;] [-i &lt;domain-ID&gt;] [-p &lt;attached-port&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>zfcp_show</b> is primarily used to get an overview of the connected storage area network. Depending on the provided command line switches the information includes participating interconnect element names, their type (e.g. switch, bridge, hub) the amount of available ports, their status and the potentially connected node ports along with their port name (WWPN) and node port ID. In addition the topology of the SAN can be displayed by providing the interconnect element ports which are used to link between the switches. The provided information can become very huge, therefore a variety of switches are provided to limit the output to the data of interest.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a &lt;adapter&gt;</b></dt> 
<dd>source adapter specified by busid, fc_host, S_ID or WWPN.</dd> 
<dt><b>-i &lt;ID&gt;</b></dt> 
<dd>show only information about domain &lt;ID&gt;.</dd> 
<dt><b>-p &lt;port&gt;</b></dt> 
<dd>show only information about attached port &lt;port&gt;.</dd> 
<dt><b>-o</b></dt> 
<dd>show online ports only.</dd> 
<dt><b>-O</b></dt> 
<dd>show offline ports only.</dd> 
<dt><b>-t</b></dt> 
<dd>show topology information only.</dd> 
<dt><b>-n</b></dt> 
<dd>show local name server information only.</dd> 
<dt><b>-c</b></dt> 
<dd>provide the information as CSV output.</dd> 
<dt><b>-v</b></dt> 
<dd>Generate verbose output.</dd> 
<dt><b>-d</b></dt> 
<dd>provide some debug output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message and exit.   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>zfcp_show -t</dt> 
<dd>Only show the topology information. The output is a brief listing describing how the various switches, bridges etc are connected to each other to form the storage area network (SAN).  </dd> 
<dt>zfcp_show -a 0.0.3c02</dt> 
<dd>Provide the standard information but use the adapter with the busid 0.0.3c02 to send the request.  </dd> 
<dt>zfcp_show -a host0</dt> 
<dd>Provide the standard information but use the adapter with the fc_host host0 to send the request.  </dd> 
<dt>zfcp_show -a 0x656000</dt> 
<dd>Provide the standard information but use the adapter with the S_ID h0x656000 to send the request.  </dd> 
<dt>zfcp_show -a 0x500507630300c562</dt> 
<dd>Provide the standard information but use the adapter with the WWPN 0x500507630300c562 to send the request.  </dd> 
<dt>zfcp_show -d</dt> 
<dd>This command line switch is only to be used in case the raw requests and responses send and received from the management server are required.  </dd> 
<dt>zfcp_show -n</dt> 
<dd>The local name server (directory server) query can be used to receive basic information about the attached SAN when no management server access is available. The output shows all ports of the local zone with their corresponding WWPN, D_ID (destiantion ID), the port type and, if available, the supported protocols.    </dd>
</dl>
