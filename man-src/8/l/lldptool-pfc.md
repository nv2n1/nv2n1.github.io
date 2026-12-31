---
title: "lldptool-pfc(8)"
name: "lldptool-pfc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lldptool-pfc/"
description: "PFC – Show / manipulate PFC TLV configuration"
---

<p>PFC – Show / manipulate PFC TLV configuration</p> <h2>SYNOPSIS</h2>
<p>lldptool -t -i ethx -V PFC [ -c [ enableTx | willing | enabled | delay ] ]</p><p>lldptool -T -i ethx -V PFC &lt;CONFIG_ARG=value ...&gt;</p><p>CONFIG_ARG:=</p><p>enableTx=&lt;yes|no&gt;</p><p>willing=&lt;yes|no|0|1&gt;</p><p>enabled=&lt;none|[0..7],[0..7],...&gt;</p><p>delay=&lt;integer value&gt;</p><h2>DESCRIPTION</h2>
<p>The PFC TLV is used to display and set current PFC TLV attributes.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>enableTx</b></dt> 
<dd>Enable the PFC TLV to be transmitted in the LLDP PDU for the specified interface.</dd> 
<dt><b>willing</b></dt> 
<dd>Display or set the willing attribute. If set to <b>yes</b> and a peer TLV is received then the peer PFC attributes will be used. If set to <b>no</b> then locally configured attributes are used.</dd> 
<dt><b>enabled</b></dt> 
<dd>Display or set the priorities with PFC enabled. The set attribute takes a comma separated list of priorities to enable, or the string <b>none</b> to disable all priorities.</dd> 
<dt><b>delay</b></dt> 
<dd>Display or set the delay attribute used to configure PFC thresholds in hardware buffers. If PFC is enabled and frames continue to be dropped due to full hardware buffers then increasing this value may help.  </dd>
</dl> <h2>Theory of Operations</h2>
<p>The PFC TLV uses the Symmetric attribute passing state machine defined in IEEE 802.1Qaz. This means the attributes used will depend on the willing bit. If the willing bit is set to 1 and a peer TLV is received then the peers attributes will be used. If the willing bit is set to 0 the local attributes will be used. When both the peer and local configuration are willing a tie breaking scheme is used. For more detailed coverage see the specification.</p>
 <h2>EXAMPLE &amp; USAGE</h2>
<dl> 
<dt>Enable PFC for priorities 1, 2, and 4 on <i>eth2</i></dt> 
<dd><b>lldptool -T -i eth2 -V PFC enabled=1,2,4</b></dd> 
<dt>Disable PFC for all priorities on <i>eth2</i></dt> 
<dd><b>lldptool -T -i eth2 -V PFC enabled=none</b></dd> 
<dt>Display configuration of PFC enabled priorities for <i>eth2</i></dt> 
<dd><b>lldptool -t -i eth2 -V PFC -c enabled</b></dd> 
<dt>Display last transmitted PFC TLV on <i>eth2</i></dt> 
<dd><b>lldptool -t -i eth2 -V PFC</b></dd>
</dl> <h2>SOURCE</h2>
<dl> 
<dt>o</dt> 
<dd>IEEE 802.1Qaz (http://www.ieee802.org/1/pages/dcbridges.html)  </dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lldptool/">lldptool</a></b>(8), <b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>John Fastabend</p>
