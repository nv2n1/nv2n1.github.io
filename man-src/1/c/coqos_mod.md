---
title: "coqos_mod(1)"
name: "coqos_mod"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coqos_mod/"
description: "coqos_mod – Suspend or resume a managed data stream"
---

<p>coqos_mod – Suspend or resume a managed data stream</p>
 <h2>SYNOPSIS</h2>
<pre><code>coqos_mod [options] action cid [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>This page is under construction.</b></p>

<p>Suspend or resume a stream through the bandwidth manager using an Atheros vendor specific VS_MOD_CONN message. This is the proper way to stop a stream flowing if the data rate exceeds the available bandwidth. Use program <b>coqos_man</b> to set stream bandwidth.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Display relative memory offsets on output. This option is the default.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Prints additional information on stdout. In particular, this option dumps outgoing Ethernet packets on stdout.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Displays program help information on stderr. This option takes precedence over all other options on the command line except version information.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Displays program version information on stderr. This option takes precedence over all other options on the command line except help information. Use this option when sending screen dumps to Atheros technical staff.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>action</i></dt> 
<dd>A symbol indicating the action to be performed on the stream identified by argument <i>cid</i>. Valid actions are &quot;<b>suspend</b>&quot; and &quot;<b>resume</b>&quot;. See <b>ACTIONS</b> for an explanation of each action.  </dd> 
<dt><i>cid</i></dt> 
<dd>A connection identifier. (<b>Charlie, expand on this.</b>) Connection ID. 2 byte number to identify the stream to delete. Byte 0 is the OrigTEI and byte one is the LLID-F.  </dd> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is &quot;<b>local</b>&quot;. See <b>DEVICES</b> for more information.  </dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>suspend</b></dt> 
<dd>Suspend the identified stream. See argument <i>cid</i> for more information.  </dd> 
<dt><b>resume</b></dt> 
<dd>Resume the identified stream. See argument <i>cid</i> for more information.  </dd>
</dl> <h2>DEVICES</h2>
<p>Ethernet MAC addresses are expressed as six hexadecimal octets optionally separated by colon. For example, the Qualcomm Atheros Local Management Address (LMA) of &quot;00b052000001&quot; may also be entered as &quot;00:b0:52:00:00:01&quot; or &quot;00b052:000001&quot;. Addresses are case insensitive and quotes are optional. In addition, some special addresses may be entered by name rather than number where names are case sensitive.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>A synonym for the &quot;broadcast&quot; address, described next.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign will respond to this address.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices recognize this address but remote and foreign devices do not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>DEVICES</h2>
<p>Ethernet MAC addresses are six hexadecimal octets optionally separated by colon. For example, the addresses &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are all valid and equivalent. Certain Ethernet device addresses are special and may be entered by name rather than number.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>A synonym for &quot;broadcast&quot;, described next.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the standard Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign will respond to this address.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices recognize this address but remote and foreign devices do not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example suspends a stream <b>805</b>. All data in this cid will be discarded and not sent over the channel.</p>

<p> <br/> # coqos_mod SPND 805 00:B0:52:BA:BE:01</p>
 <h2>SEE ALSO</h2>
<p><b>coqos_add</b>(<b>1</b>), <b>coqos_info</b>(<b>1</b>), <b>coqos_man</b>(<b>1</b>), <b>coqos_rel</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Bill Wike <br/> Nathaniel Houghton <br/> Charles Maier</p>
