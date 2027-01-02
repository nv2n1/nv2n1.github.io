---
title: "int6klog(1)"
name: "int6klog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6klog/"
description: "int6klog – Qualcomm Atheros Log Retrieval Utility"
---

<p>int6klog – Qualcomm Atheros Log Retrieval Utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6klog [options] [device] [device] [...] [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Read and print the device watchdog and checkpoint report on stdout for subsequent analysis by Atheros Technical Support. Report output is in XML format and contains base-64 encoded binary data returned by the device. Aside from the XML tags, output is not in human readable format.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>C</b></dt> 
<dd>Return customer log. This option has no effect unless used with option <b>-r</b> and is for EoC only.  </dd> 
<dt>-<b>c</b></dt> 
<dd>Clear report. This option is independent of options <b>-r</b><b> and </b><b>-C</b>.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>f</b></dt> 
<dd>Specifies the output format. Possible values are &quot;xml&quot; and &quot;raw&quot;. &quot;xml&quot; will output the watchdog and checkpoint log in the customer XML xlog format. &quot;raw&quot; will output the watchdog log in the Engineering Device Manager .log format.  </dd> 
<dt>-<b>i</b> <i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Read watchdog log. This is not the default option and must be specified when needed.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. See <b>DEVICES</b> for information about symbolic device addresses.  </dd>
</dl> <h2>LOGFILES</h2>
<p>Log files are save in binary format by default but they can also be saved in XML format by adding option <b>-x</b> to the command line. By convention, binary log files have a <b>.log</b> extension and XML log files have a <b>.xlog</b> extension. The extension is not critical but it helps us determine the format before we open the file.</p>
 <h2>DEVICES</h2>
<p>Powerline devices use Ethernet Media Access Control (MAC) addresses. MAC addresses are 12 hexadecimal digits (<b>0123456789ABCDEFabcdef</b>) in upper, lower or mixed case. Individual octets may be separated by colons, for clarity, but not all octets need to be seperated. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>The following MAC addresses are special and may be expressed by name instead of number.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Equivalent to &quot;broadcast&quot;, described next.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the standard Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign will respond to this address.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices will recognize this address but remote and foreign devices will not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Atheros Communications, Ocala FL USA. Consequently, public information is not available. Atheros Communications reserves the right to modify message structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example reads the Watchdog and Checkpoint Report from device <b>00:B0:52:BA:BE:02</b> and prints them on stdout in XML format. The output contains data segments formatted in base-64 notation which preserved data integrity when read or transmitted in text format.</p>

<p> <br/> # int6klog 00:B0:52:BA:BE:02</p>

<p>The next example does the same thing but pipes output to file <b>temp.log</b>. Atheros recommends using a <b>.log</b> extension for compatibility with the WIndows Device Manager.</p>

<p> <br/> # int6klog 00:B0:52:BA:BE:02 &gt; temp.log</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6k</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>int6khost</b>(<b>1</b>), <b>int6kid</b>(<b>1</b>), <b>int6krate</b>(<b>1</b>), <b>int6krule</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>), <b>int6kwait</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
