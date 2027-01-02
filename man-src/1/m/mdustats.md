---
title: "mdustats(1)"
name: "mdustats"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdustats/"
description: "mdustats – MDU traffic statistics"
---

<p>mdustats – MDU traffic statistics</p>
 <h2>SYNOPSIS</h2>
<pre><code>mdustats [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Collect and display MDU traffic statistics using the Qualcomm Atheros vendor specific VS_MDU_TRAFFIC_STATS message.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b><i> command</i></dt> 
<dd>An integer indicating the type of statistics to be collected and reported. Permitted values are <b>0</b> through <b>255</b> decimal but only <b>4</b> through <b>15</b> are valid at this time. This option is mandatory because the default value of <b>0</b> is invalid. <br/> 4 - retrieve traffic statistics on the slave side <br/> 5 - retrieve traffic statistics (master TX/RX) collected on the master side <br/> 6 - retrieve traffic statistics (slave TX/RX) collected on the master side <br/> 7 - retrieve traffic statistics (master/slave TX/RX) collected on the master side <br/> 8 - clear traffic statistics on the slave side <br/> 9 - clear traffic statistics (master TX/RX) colleted on the master side <br/> 10 - clear traffic statistics (slave TX/RX) collected on the master side <br/> 11 - clear traffic statistics (master/slave TX/RX) collected on the master side <br/> 12 - retrieve then clear traffic statistics collected on the slave side <br/> 13 - retrieve then clear traffic statistics (master TX/RX) collected on the master side <br/> 14 - retrieve then clear traffic statistics (slave TX/RX) collected on the master side <br/> 15 - retrieve then clear traffic statistics (master/slave TX/RX) collected on the master side  </dd> 
<dt>-<b>s</b><i> session</i></dt> 
<dd>The session identifier used to associate request/confirm message pairs. Valid identifiers are <b>0</b> through <b>255</b>. The default is <b>0</b>.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>u</b><i> unit</i></dt> 
<dd>The slave unit number. This is the same as the slave Terminal Equipment Identifier or <b>TEI</b>. Valid unit numbers are <b>0</b> through <b>255</b>. Unit <b>0</b> is the default. This option is ignored when option <b>-c</b> specified any of the &quot;slave side&quot; commands <b>4</b>, <b>8</b> or <b>12</b>.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Cause the program to exit on the first error instead of continuing with remaining iterations, operations or devices. Normally, the program reports errors and moves on to the next operation, iteration or device depending on the command line.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The Ethernet hardware address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. as explained in the <b>DEVICES</b> section.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline devices use Ethernet hardware, or Media Access Control (MAC), addresses. Device addresses are expressed as 12 hexadecimal digits (<b>0123456789ABCDEFabcdef</b>) in upper, lower or mixed case. Individual octets may be separated by colons, for clarity, but not all octets need to be seperated. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>These symbolic addresses are recognized by this program and may be used instead of the actual address value.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Equivalent to &quot;broadcast&quot;, described next.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the standard Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign will respond to this address.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices will recognize this address but remote and foreign devices will not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros <i>Powerline Firmware Technical Reference Manual</i> for more information about MDU powerline configuration and the VS_MDU_TRAFFIC_STATS message type.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example collects and displays MDU traffic statistics on the slave side of the local device because option <b>-c</b> is <b>4</b>. The local device is implicit because no device is specified on the command line.</p>

<p> <br/> # mdustats -c 4</p>

<p>The next example collects and displays MDU traffic statistics for slave <b>2</b> on the master side of device <b>00:b0:52:9F:E0:14</b> because option <b>-c</b> is <b>5</b> and option <b>-s</b> is <b>2</b>. The master device is explicit in this example.</p>

<p> <br/> # mdustats -c 5 -u 2 00b0529FE014</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>), <b>sada</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
