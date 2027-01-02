---
title: "plcfwd(1)"
name: "plcfwd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcfwd/"
description: "plcfwd – Qualcomm Atheros Forward Configuration"
---

<p>plcfwd – Qualcomm Atheros Forward Configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcfwd [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Set VLAN and MAC address lookup for tx path traffic. Setup requests are processed by master PLC device attached to the local device. Upon receiving the request MME, the PLC device will send a confirm MME back with the results to the originating host.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>A</b></dt> 
<dd>Add VLANIDs of multiple slaves to memory.  </dd> 
<dt>-<b>C</b></dt> 
<dd>Commit configruation to flash memory.  </dd> 
<dt>-<b>D</b><i> VLANID</i></dt> 
<dd>Set the default VLAN ID expressed as a 32-bit decimal value.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>f</b><i> filename</i></dt> 
<dd>Read additional device addresses and VLAN IDs from the named file. This option may appear multiple times and may appear in addition option -z. Each occurance of this option adds one or more entries to the VLANID table used by options <b>-A</b> or <b>-R</b>. The format used on each line of this file is identical to that used by option <b>-z</b>.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>l</b><i> length</i></dt> 
<dd>The read data length in bytes. This option is ignored during other operations. The length is expressed in decimal. The default is <b>0</b> bytes.  </dd> 
<dt>-<b>M</b><i> state</i></dt> 
<dd>Enable or disable VLANID forwarding on the master. Valid states are <b>0</b> to disable and <b>1</b> but values up to <b>255</b> are permitted. Keywords &quot;<b>on</b>&quot; and &quot;<b>enable</b>&quot; are the same as <b>1</b>. Keywords &quot;<b>off</b>&quot; and &quot;<b>disable</b>&quot; are the same as <b>0</b>.  </dd> 
<dt>-<b>o</b><i> offset</i></dt> 
<dd>The read data offset in bytes. This option is ignored during other operations. The offset is expressed in hexadecimal. The default is <b>0</b> bytes;  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>R</b></dt> 
<dd>Remove VLANIDs of multiple slaves from memory.  </dd> 
<dt>-<b>S</b><i> state</i></dt> 
<dd>Enable or disable VLANID forwarding on all slaves. Valid states are <b>0</b> to disable and <b>1</b> but values up to <b>255</b> are permitted. Keywords &quot;<b>on</b>&quot; and &quot;<b>enable</b>&quot; are the same as <b>1</b>. Keywords &quot;<b>off</b>&quot; and &quot;<b>disable</b>&quot; are the same as <b>0</b>.  </dd> 
<dt>-<b>t</b><i> timeout</i></dt> 
 
<dt>-<b>v</b></dt> 
<dd>Prints additional information on stdout. In particular, this option dumps outgoing Ethernet packets on stdout.  </dd> 
<dt>-<b>z</b><i> address</i>,<i>id</i>[,<i>id</i>[,...]]</dt> 
<dd>A device address and associated VLAN IDs separated by commas. This option may appear multiple times and may appear in addition option -f. Each occurance of this option adds one entry to the VLANID table used by options <b>-A</b> or <b>-R</b>. The string format used here is identical to that used on each line of input files named by option <b>-f</b>.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Displays program help information on stderr. This option takes precedence over all other options on the command line except version information.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Displays program version information on stderr. This option takes precedence over all other options on the command line except help information. Use this option when sending screen dumps to Atheros technical staff.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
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
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for technical information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example reads <b>100</b> bytes starting at offset <b>0x24</b>. The operation is <b>read</b> because no other operation is specifed using <b>-A</b>, <b>-C</b>, <b>-R</b><b>, </b><b>-M</b> or <b>-S</b>. The offset is always in hexadecimal and length is always in decimal.</p>

<p> <br/> # plcfwd -o 24 -l 100</p>

<p>The following example adds three VLAN IDs to the VLANID table on device <b>00:B0:52:CA:FE:08</b>. Option <b>-z</b> creates the VLANID table and option <b>-A</b> adds table content to the device. This program supports up to 10 VLAN IDs per entry but PLC firmware supports 8 maximum.</p>

<p> <br/> # plcfwd -A -z 00:B0:52:CA:FE:08,2300,2313,2415</p>

<p>The following example does the same thing but adds three table entries. The first entry is enclosed in quotes because spaces appear in the entry. The third entry has more than 10 VLAN IDs. The program will discard the last ID without indication but PLC firmware should report an error because there are more than 8 IDs reported in the request message.</p>

<p> <br/> # plcfwd -A -z &quot;00:B0:52:CA:FE:08, 2300, 2313 , 2415&quot; -z 00B052BABE01,0100 -z 00B052888888,100,200,300,400,500,600,700,800,900,1000,1100</p>

<p>To avoid typing the above command line many times, you can save the entries in file <b>plcfwd.txt</b>, like so ...</p>

<p> <br/> 00:B0:52:CA:FE:08, 2300, 2313 , 2415 <br/> 00B052BABE01,0100 <br/> 00B052888888,100,200,300,400,500,600,700,800,900,1000,1100</p>

<p>The next example adds these entries to the VLANID table by naming the file that contains the entries using option <b>-f</b>.</p>

<p> <br/> # plcfwd -A -f plcfwd.txt</p>

<p>The next example removes the same entries to the VLANID table.</p>

<p> <br/> # plcfwd -R -f plcfwd.txt</p>

<p>Of course, you can combine options <b>-z</b> and <b>-f</b> to cumulative effect.</p>
 <h2>SEE ALSO</h2>
<p><b>PLC</b>(<b>1</b>),</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
