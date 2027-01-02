---
title: "plcrate(1)"
name: "plcrate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcrate/"
description: "plcrate – Qualcomm Atheros AR7x00 PHY Rate Monitor"
---

<p>plcrate – Qualcomm Atheros AR7x00 PHY Rate Monitor</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcrate [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The Atheros PHY Rate Utility polls one or more devices and prints the average transmit and receive PHY rates between a device and each neighboring network device. Output is column-oriented and suitable for loading into a spreadsheet or being read by a simple program.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>CHIPSETS</h2>
<p>QCA6410, QCA7000, QCA7420</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b></dt> 
<dd>Display coded PHY rates. Coded PHY rates are displayed by default so this option is redundant but it has been kept for backword compatibility. This option and option <b>-u</b> are mutually exclusive.  </dd> 
<dt>-<b>d </b><i>seconds</i></dt> 
<dd>Traffic duration in seconds per connection. Directional traffic is systematically sent between each pair of powerline network devices for this period of time. Consequently, the total time needed to generate traffic between all network devices will be approximately <b>n!</b> times this value, so don''t get carried away. The minimum value is <b>1</b> second and the maximum value is <b>60</b> seconds.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>n</b></dt> 
<dd>Reads the average transmit and receive PHY rate for wach device using VS_NW_INFO and prints it on stdout. Each output line displays the ethernet interface, source address, destination address and either the transmit or receive PHY rate.  </dd> 
<dt>-<b>o </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enter quiet mode. Progress messages are suppressed.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Reads device hardware and software revision information using VS_SW_VER and prints it on stdout.  </dd> 
<dt>-<b>R</b></dt> 
<dd>Resets the device using VS_RS_DEV.  </dd> 
<dt>-<b>s</b></dt> 
<dd>Generate only TX traffic between the local device and each remote device on powerline network. This option is useful to speed up PLC network testing if the test is run on every node and each receiving side is checked individually. In other words: this flag is only used in combination with <b>-t</b> (one-to-many), not when generating traffic between all powerline peers.  </dd> 
<dt>-<b>t</b></dt> 
<dd>Generate powerline traffic between the local device and each remote device on each powerline network connected to the host. It does not generate any traffic between remote powerline device pairs. This option is especially useful when remote powerline devices are not connected to Ethernet devices capable of sending traffic back to the host.  </dd> 
<dt>-<b>T</b></dt> 
<dd>Generate powerline traffic between all devices on each powerline network connected to the host. This option is similar to option <b>-t</b> but it takes much longer because traffic is systematically generated between each pair of powerline devices. Consequently, the time to complete will increase factorially as the number of network devices increases. Such complete traffic path coverage is not always needed.  </dd> 
<dt>-<b>u</b></dt> 
<dd>Display un-coded PHY rates. Coded PHY rates are displayed by default. This option and option <b>-c</b> are mutually exclusive.  </dd> 
<dt>-v</dt> 
<dd>Enter verbose mode. All Etherenet frames sent or received by the program are displayed on stdout.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Exit program on first error with a non-zero exit code. This option allows shell scripts to detect failed or incomplete operations and take the appropriate action.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>device</b></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. See <b>DEVICES</b> for information about symbolic device addresses.  </dd>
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
 <h2>EXAMPLES</h2>
<p>The following example displays the average transmit and receive PHY rates from each of two devices. One is a local device connected to interface <b>eth2</b> and the other is a remote device at the far end of the powerline. In this case, they are the only two devices on the powerline network. Observe the recipricol rates shown.</p>

<p> <br/> # plcrate -ni eth2 00:B0:52:00:00:AA 00:B0:52:00:00:BB <br/> eth2 00:B0:52:00:00:AA 00:B0:52:00:00:BB TX 163 mbps <br/> eth2 00:B0:52:00:00:AA 00:B0:52:00:00:BB RX 176 mbps <br/> eth2 00:B0:52:00:00:BB 00:B0:52:00:00:AA TX 176 mbps <br/> eth2 00:B0:52:00:00:BB 00:B0:52:00:00:AA RX 163 mbps</p>

<p>The following example generates powerline traffic between the local device and each remote device because option <b>-t</b> is present. It then displays the PHY rate read from the local device.</p>

<p> <br/> # plcrate -tni eth2 <br/> eth2 00:B0:52:00:00:AA 00:B0:52:00:00:BB TX 163 mbps <br/> eth2 00:B0:52:00:00:AA 00:B0:52:00:00:BB RX 176 mbps</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>PLC</b>(<b>1</b>), <b>amprate</b>(<b>1</b>), <b>int6krate</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Nathaniel Houghton <br/> Charles Maier</p>
