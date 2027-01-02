---
title: "int6keth(1)"
name: "int6keth"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6keth/"
description: "int6keth – Qualcomm Atheros Ethernet PHY Settings"
---

<p>int6keth – Qualcomm Atheros Ethernet PHY Settings</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6keth [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read or write INT6x00 Ethernet PHY Settings using VS_ENET_SETTINGS.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>a </b><i>mode</i></dt> 
<dd>Advertise auto-negotiate capabilities. This option takes effect when option <b>-w</b> is present. It is ignored when option <b>-r</b> is present. Valid values are &quot;<b>1000Full</b>&quot;, &quot;<b>100Full</b>&quot;, &quot;<b>100Half</b>&quot;, &quot;<b>10Full</b>&quot; and &quot;<b>10Half</b>&quot;. The default value is no advertisement of capabilities.  </dd> 
<dt>-<b>d </b><i>mode</i></dt> 
<dd>Device duplex transmission mode. This option takes effect when option <b>-w</b> is present. It is ignored when option <b>-r</b> is present. Valid values are &quot;<b>Half</b>&quot; and &quot;<b>Full</b>&quot;. The default value is &quot;<b>Half</b>&quot;.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>f </b><i>control</i></dt> 
<dd>Flow control enable. This option takes effect when option <b>-w</b> is present. It is ignored when option <b>-r</b> is present. Valid values are &quot;<b>On</b>&quot;, &quot;<b>Off</b>&quot;, &quot;<b>Tx</b>&quot; and &quot;<b>Rx</b>&quot;. The default value is &quot;<b>Off</b>&quot;.  </dd> 
<dt>-<b>n </b><i>mode</i></dt> 
<dd>Auto-negotiate mode. This option takes effect when option <b>-w</b> is present. It is ignored when option <b>-r</b> is present. Valid values are &quot;<b>On</b>&quot; and &quot;<b>Off</b>&quot;. The default value is &quot;<b>On</b>&quot;.  </dd> 
<dt>-<b>p</b><i> number</i></dt> 
<dd>The ethernet port number. Available port numbers differ with chipset and firmware version so consult the appropriate technical documentation. Permitted values are <b>0</b> through <b>7</b>. The default port is <b>0</b>.  </dd> 
<dt>-<b>s </b><i>speed</i></dt> 
<dd>Network transmission speed in mbps. This option takes effect when option <b>-w</b> is present. It is ignored when option <b>-r</b> is present. Valid values are &quot;<b>10</b>&quot;, &quot;<b>100</b>&quot; and &quot;<b>1000</b>&quot;. The default value is &quot;<b>10</b>&quot;.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Read settings from the Ethernet interface on the designated port. If present, or implied by default, then options <b>-a</b>, <b>-d</b>, <b>-f</b>, <b>-n</b> and <b>-s</b> have no effect. This option and option <b>-w</b> are mutually exclusive.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>w</b></dt> 
<dd>Write settings to the Ethernet interface on the specified port. Be sure to specify all settings to avoid writing default values. This option and option <b>-r</b> are mutually exclusive.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. See <b>DEVICES</b> for information.  </dd>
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
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify message structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>) <b>int6kid</b>(<b>1</b>), <b>int6krule</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
