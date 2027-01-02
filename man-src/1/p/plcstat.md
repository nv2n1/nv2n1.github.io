---
title: "plcstat(1)"
name: "plcstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcstat/"
description: "plcstat – Qualcomm Atheros AR7x00 Link Statistics"
---

<p>plcstat – Qualcomm Atheros AR7x00 Link Statistics</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcstat [options] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The Atheros Device Statistics Utility polls a device and prints network and link statistics in various formats suitable for use by other programs. This is a work in progress so user feedback is encouraged. Link statistics are only valid between one powerline device and another.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>COMMENTS</h2>
<p>This program is identical to legacy program <b>int6kstat</b> but uses version <b>1</b> of the Qualcomm Atheros <b>VS_NW_INFO</b> Atheros vendor-specific message. Older firmware versions may not recognize this message version.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>C</b></dt> 
<dd>Clear device link statistics using VS_LNK_STATS. Statistics are read and cleared then displayed. The statistics that are read and displayed depend on options <b>-d</b>, <b>-p</b> and <b>-s</b> but all link statistics are cleared.  </dd> 
<dt>-<b>d </b><i>direction</i></dt> 
<dd>Return statistics for the specified direction using VS_LNK_STATS. Direction can be <b>0</b>=tx, <b>1</b>=rx, <b>2</b>=both or &quot;<b>rx</b>&quot;, &quot;<b>tx</b>&quot; or &quot;<b>both</b>&quot;.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i</b></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>l </b><i>count</i></dt> 
<dd>Define the number of times that the command will be repeated for each device specified. Normally, you will repeat operations on one device only.  </dd> 
<dt>-<b>m</b></dt> 
<dd>Displays network membership information, as seen by one device, using VS_NW_INFO. Use option <b>-t</b> for complete network topology seen by the local host.  </dd> 
<dt>-<b>p </b><i>peernode</i></dt> 
<dd>Ethernet hardware address of the peer node for VS_LNK_STATS. This option is required for all Link ID values except <b>0xFC</b>. The default is <b>00:00:00:00:00:00</b>.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enter quiet mode. Progress messages are suppressed.  </dd> 
<dt>-<b>s </b><i>linkid</i></dt> 
<dd>The Link ID for VS_LNK_STATS. Link ID values range from <b>0</b> through <b>255</b> but not all values are accepted by the device firmware. Values may be expressed in decimal, binary prefixed with &quot;<b>0b</b>&quot; or hexadecimal prefixed by &quot;<b>0x</b>&quot;. Many valid values can be expressed by name. Valid values are listed and explained under <b>LINKID</b>. The default Link ID is <b>0xFC</b>.  </dd> 
<dt>-<b>t</b></dt> 
<dd>Display network topology using VS_SW_VER and VS_NW_INFO messages. This option is similar to option <b>-m</b> but provides complete network topology plus device hardware and firmware version. Topology is relative to the queried powerline device(s) given on the command line. If no device is given explicitly, then it is tried to determine all local devices (you can also use <b>local</b> instead). However, this can fail if you have the local powerline device(s) not directly connected but via a switch which does not broadcast the Qualcomm Atheros vendor specific Local Management Address (LMA) to all ports.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Enter verbose mode. All Etherenet frames sent or received by the program are displayed on stdout.  </dd> 
<dt>-<b>w </b><i>seconds</i></dt> 
<dd>Defines the number of <i>seconds</i> to wait before repeating command line options. This option has no effect unless option -<b>l</b> is also specified with a non-zero value.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>device</b></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. See <b>DEVICES</b> for information about symbolic device addresses.  </dd>
</dl> <h2>LINKID</h2>
<dl> 
<dt><b>0x00</b>,<b>CSMA-CAP0</b></dt> 
<dd>Display CSMA statistics for CAP0 traffic using a single peer node. The peer node MAC address must be specified using option <b>-p</b>.  </dd> 
<dt><b>0x01</b>,<b>CSMA-CAP1</b></dt> 
<dd>Display CSMA statistics for CAP1 traffic using a single peer node. The peer node MAC address must be specified using option <b>-p</b>.  </dd> 
<dt><b>0x02</b>,<b>CSMA-CAP2</b></dt> 
<dd>Display CSMA statistics for CAP2 traffic using a single peer node. The peer node MAC address must be specified using option <b>-p</b>.  </dd> 
<dt><b>0x03</b>,<b>CSMA-CAP3</b></dt> 
<dd>Display CSMA statistics for CAP3 traffic using a single peer node. The peer node MAC address must be specified using option <b>-p</b>.  </dd> 
<dt><b>0xF8</b>,<b>CSMA-PEER</b></dt> 
<dd>Display CSMA statistics for all traffic using a single peer node. The peer node MAC address must be specified using option <b>-p</b>.  </dd> 
<dt><b>0xFC</b>,<b>CSMA-ALL</b></dt> 
<dd>Display CSMA statistics for all traffic with all peer nodes. A peer node MAC address is not needed and will be ignored if provided. This value is the default for option <b>-s</b>.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline devices use Ethernet Media Access Control (MAC) addresses. A MAC address is a 48-bit value entered as 12 hexadecimal digits in upper, lower or mixed character case. Octets may be separated with colons for clarity. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>The following MAC addresses are special and may be entered by name instead of number.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Same as &quot;broadcast&quot;.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign recognize messages sent to this address. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices recognize this address but remote and foreign devices do not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>plcrate</b>(<b>1</b>), <b>plcstat</b>(<b>1</b>), <b>plctool</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
