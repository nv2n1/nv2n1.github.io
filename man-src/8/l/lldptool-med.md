---
title: "lldptool-med(8)"
name: "lldptool-med"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lldptool-med/"
description: "LLDP-MED – Show / manipulate MED TLV configurations"
---

<p>LLDP-MED – Show / manipulate MED TLV configurations</p> <h2>SYNOPSIS</h2>
<p>lldptool -t -i ethx -V [ TLV_TYPE ] enableTx</p><p>lldptool -T -i ethx -V [ TLV_TYPE ] enableTx = { yes | no }</p><p>lldptool -T -i ethx -V LLDP-MED devtype = { class1 | class2 | class3 | none }</p><p>lldptool -t -i ethx -V LLDP-MED devtype</p><p>TLV_TYPE : = {LLDP-MED | medCap | medPolicy | medLoc | medPower | medHwRev | medFwRev | medSwRev | medSerNum | medManuf | medModel | medAssetID }</p><h2>DESCRIPTION</h2>
<p>The <b>LLDP-MED</b> extensions support the Link Layer Discovery Protocol for <b>Media Endpoint Devices</b> defined in the <b>ANSI/TIA-1057-2006</b> document. Each TLV can be configured as a <b>class1</b> , <b>class2</b> or <b>class3</b> device. Class I devices are the most basic class of Endpoint Device, Class II devices support media stream capabilities and Class III devices directly support end users of the IP communication system. See <b>ANS-TIA-1057</b> for clarification of class types.</p>

 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>enableTx</b></dt> 
<dd>Enables the TLV to be transmitted</dd> 
<dt><b>devtype</b></dt> 
<dd>Set or query the class type of the device.  </dd>
</dl> <h2>TLV_TYPE</h2>
<p>List of supported TLV specifiers applicable to Media Endpoint Devices.</p>

<dl> 
<dt><b>LLDP-MED</b></dt> 
<dd>apply arguments to all supported MED TLVs.  </dd> 
<dt><b>medCAP</b></dt> 
<dd>LLDP-MED Capabilities TLV  </dd> 
<dt><b>medPolicy</b></dt> 
<dd>LLDP-MED Network Policy TLV  </dd> 
<dt><b>medLoc</b></dt> 
<dd>LLDP-MED Location TLV  </dd> 
<dt><b>medPower</b></dt> 
<dd>LLDP-MED Extended Power-via-MDI TLV  </dd> 
<dt><b>medHwRev</b></dt> 
<dd>LLDP-MED Hardware Revision TLV  </dd> 
<dt><b>medFwRev</b></dt> 
<dd>LLDP-MED Firmware Revision TLV  </dd> 
<dt><b>medSwRev</b></dt> 
<dd>LLDP-MED Software Revision TLV  </dd> 
<dt><b>medSerNum</b></dt> 
<dd>LLDP-MED Serial Number TLV  </dd> 
<dt><b>medManuf</b></dt> 
<dd>LLDP-MED Manufacturer Name TL  </dd> 
<dt><b>medModel</b></dt> 
<dd>LLDP-MED Model Name TLV  </dd> 
<dt><b>medAssetID</b></dt> 
<dd>LLDP-MED Asset ID TLV  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<dl> 
<dt>Enable class1 MED device on <i>eth2</i></dt> 
<dd><b>lldptool -T -i eth2 -V LLDP-MED enableTx=yes devtype=class1</b></dd> 
<dt>Query class type of MED on <i>eth2</i></dt> 
<dd><b>lldptool -t -i eth2 -V LLDP-MED -c devtype</b></dd> 
<dt>Query transmit state of medPolicy on device <i>eth2</i></dt> 
<dd><b>lldptool -t -i eth2 -V medPolicy -c enableTx</b></dd>
</dl> <h2>SOURCE</h2>
<dl> 
<dt>o</dt> 
<dd>Link Layer Discovery Protocol for Media Endpoint Devices (http://www.tiaonline.org/standards/technology/voip/documents/ANSI-TIA-1057_final_for_publication.pdf)  </dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lldptool/">lldptool</a></b>(8), <b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>John Fastabend</p>
