---
title: "lldptool-evb(8)"
name: "lldptool-evb"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lldptool-evb/"
description: "evb – Show / manipulate EVB TLV configuration"
---

<p>evb – Show / manipulate EVB TLV configuration</p> <h2>SYNOPSIS</h2>
<p>lldptool -t -g ncb -i ethx -V evbCfg -c enableTx</p><p>lldptool -T -g ncb -i ethx -V evbCfg -c enableTx=[yes|no]</p><p>lldptool -t -g ncb -i ethx -V evbCfg -c fmode</p><p>lldptool -T -g ncb -i ethx -V evbCfg -c fmode=[bridge|reflectiverelay]</p><p>lldptool -t -g ncb -i ethx -V evbCfg -c capabilities</p><p>lldptool -T -g ncb -i ethx -V evbCfg -c capabilities=[rte|ecp|vdp|none]</p><p>lldptool -t -g ncb -i ethx -V evbCfg -c rte</p><p>lldptool -T -g ncb -i ethx -V evbCfg -c rte=[&lt;rte&gt;]</p><p>lldptool -t -g ncb -i ethx -V evbCfg -c vsis</p><p>lldptool -T -g ncb -i ethx -V evbCfg -c vsis=[&lt;number of vsis&gt;]</p><h2>DESCRIPTION</h2>
<p>The EVB TLV is a TLV to announce the station and bridge's edge virtual bridging (evb) capabilities and request the bridge forwarding mode. If both sides have agree on edge control protocol (ECP), VSI discovery protocol (VDP) capabilities, both sides can exchange VDP TLV using ECP frames. The vsis parameter will set the maximum number of VSIs and show the number of currently configured VSIs.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>enableTx</b></dt> 
<dd>Enables the EVB TLV to be transmitted</dd> 
<dt><b>fmode</b></dt> 
<dd>shows or sets the forwarding mode between bridge (default) or reflectiverelay (RR).</dd> 
<dt><b>capabilities</b></dt> 
<dd>shows or sets the local capabilities that are announced to the adjacent switch in the TLV. This parameter will accept any combination of rte, vdp or ecp, separated by &quot;,&quot;. Use the keyword &quot;none&quot; if you do not want to set any capabilities.</dd> 
<dt><b>rte</b></dt> 
<dd>shows or set the local run time exponent (RTE). The RTE will be used as the base for the timing of the ECP and VDP protocols.</dd> 
<dt><b>vsis</b></dt> 
<dd>shows or sets the number of virtual station interfaces (VSIs) that are announced to the adjacent switch in the TLV. This parameter expects a number between 0 and 65535.  </dd>
</dl> <h2>Theory of Operation</h2>
<p>The EVB TLV is used to announce and exchange supported parameters between the station and an adjacent switch. The TLV uses the nearest customer bridge agent.</p>
<p>If &quot;reflectiverelay&quot; is set as forwarding mode, the switch will allow &quot;reflection&quot; of frames coming from different sources at the same port back to the port. This will allow communication between virtual machines on the same host via the switch.</p>
<p>The capabilities parameter is used to set RTE, ECP and VDP support. VDP TLVs in ECP frames can only be exchanged if both sides agree on ECP and VDP as capabilities. RTE will be used as the base timing parameter for ECP and VDP.</p>
 <h2>EXAMPLE &amp; USAGE</h2>
<dl> 
<dt>Display locally configured values for <i>eth8</i></dt> 
<dd><b>lldptool -t -g ncb -i eth8 -V evbCfg</b></dd> 
<dt>Display remotely configured values for <i>eth8</i></dt> 
<dd><b>lldptool -n -g ncb -t -i eth8 -V evbCfg</b></dd> 
<dt>Display whether evb tlv is configured for tx on <i>eth8</i></dt> 
<dd><b>lldptool -t -g ncb -i eth8 -V evbCfg -c enableTx</b></dd> 
<dt>Display the currently requested forwarding mode for <i>eth8</i></dt> 
<dd><b>lldptool -t -g ncb -i eth8 -V evbCfg -c fmode</b></dd> 
<dt>Set the forwarding mode to reflective relay</dt> 
<dd><b>lldptool -T -g ncb -i eth8 -V evbCfg -c fmode=reflectiverelay</b></dd> 
<dt>Display the currently configured capabilities</dt> 
<dd><b>lldptool -t -g ncb -i ethx -V evbCfg -c capabilities</b></dd> 
<dt>Set the locally possible capabilities to RTE, ECP and VDP</dt> 
<dd><b>lldptool -T -g ncb -i ethx -V evbCfg -c capabilities=rte,ecp,vdp</b></dd> 
<dt>Resets the locally possible capabilities to &quot;none&quot;</dt> 
<dd><b>lldptool -T -g ncb -i ethx -V evbCfg -c capabilities=none</b></dd> 
<dt>Display the locally configured value for RTE</dt> 
<dd><b>lldptool -t -g ncb -i ethx -V evbCfg -c rte</b></dd> 
<dt>Set the value for RTE</dt> 
<dd><b>lldptool -T -g ncb -i ethx -V evbCfg -c rte=[&lt;rte&gt;]</b></dd> 
<dt>Display the configured maximum number of VSIs</dt> 
<dd><b>lldptool -t -g ncb -i ethx -V evbCfg -c vsis</b></dd> 
<dt>Set the maximum number of VSIs</dt> 
<dd><b>lldptool -T -g ncb -i ethx -V evbCfg -c vsis=[&lt;number of vsis&gt;]</b>   </dd>
</dl> <h2>SOURCE</h2>
<dl> 
<dt>o</dt> 
<dd>IEEE 802.1Qbg (http://www.ieee802.org/1/pages/802.1bg.html)  </dd>
</dl> <h2>NOTES</h2>
<p>Currently the code in lldpad reflects draft 0 of the upcoming standard. EVB TLVs on the wire can be decoded with wireshark &gt; v1.6.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lldptool-vdp/">lldptool-vdp</a></b>(8), <b><a href="/docs/linux/man/8-lldptool/">lldptool</a></b>(8), <b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Jens Osterkamp</p>
