---
title: "int6kmod(1)"
name: "int6kmod"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6kmod/"
description: "int6kmod – Qualcomm Atheros Powerline Device Module Manager"
---

<p>int6kmod – Qualcomm Atheros Powerline Device Module Manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6kmod [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read or write Atheros custom powerline modules using VS_MODULE_OPERATION messages. Modules may be read from a device and written to a file or read from a file and written to a device. Modules may have any of several formats and purposes. Where the firmware permits, this program can now read modules in excess of 1400 bytes and can write multiple modules that exceed 1400 bytes in one operation.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>d</b></dt> 
<dd>Read the specified module from NVRAM and write to standard output in hexadecimal dump format. The module is identified by module and sub-module using options <b>-t</b> and <b>-s</b>. Runtime firmware will report an error if the module is not available. The session identifier is not required for a module read operation and is ignored. The largest module that can be read is 1400 bytes. This option and option <b>-m</b> are mutually exclusive.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>m </b><i>filename</i></dt> 
<dd>Read the specified module from NVRAM and write it to the named file. The module is identified by module and sub-module using options <b>-t</b> and <b>-s</b>. Runtime firmware will report an error if the module is not available. The session identifier is not required for a module read operation and is ignored. The largest module that can be read is 1400 bytes. This option and option <b>-d</b> are mutually exclusive.  </dd> 
<dt>-<b>M </b><i>filename</i></dt> 
<dd>Read the named module file and download it to the named device and commit NVRAM. The module is assigned to a module and sub-module identifier using options <b>-t</b> and <b>-s</b>. Runtime firmware will reject modules having invalid module and sub-mocule identifiers. Module files must be a multiple of four bytes or an error will occur. As implemented, int6kmod will reject files exceeding 1400 bytes but this restriction will be removed in later versions.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>s </b><i>sub-module-id</i></dt> 
<dd>The sub-module identifier expressed as a 16-bit hexadecimal value with optional <b>0x</b> prefix. This identifier indicates a specific module with the module class specified using option <b>-t</b>. Any 16-bit value is permitted but only certain values are accepted by device firmware depending on firmware type and revision. The default value is <b>0x0000</b>.  </dd> 
<dt>-<b>S </b><i>session-id</i></dt> 
<dd>The session identifier expressed as a 32-bit hexadecimal value with optional <b>0x</b> prefix. The session identifier value is arbitrary and so any 32-bit value is permitted but 0x00000000 and 0xFFFFFFFF are illegal. The <b>0x</b> prefix is optional for this argument. The default <i>session-id</i> is 0x78563412.  </dd> 
<dt>-<b>t </b><i>module-id</i></dt> 
<dd>The module identifier expressed as a 16-bit hexadecimal value with optional <b>0x</b> prefix. This identifier indicates the module type or class. Option <b>-s</b> indicates the specific member of a module class. Any 16-bit value is permitted but only certain values will be accepted by device firmware. The default value is <b>0x0000</b>.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>w</b></dt> 
<dd>Write settings to the device instead of reading settings from the device. If omitted then settings are read from the device and displayed. If present, the user should specify all settings to avoid writing default values to the device.  </dd> 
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
<p>The following command reads module file <b>abc.bin</b> and writes it to the local device. The module identifier <b>0x1000</b> indicates that it is an <b>MDIO Init</b> module. The sub-module identifer defaults to <b>0x0000</b> because option <b>-s</b> is omitted. The session identifier defaults to <b>0x78563412</b> because option <b>-S</b> is omitted. The operation takes place in three steps. The last step may take 2 or 3 seconds to complete.</p>

<p> <br/> # int6kmod -M abc.bin -t 0x1000 <br/> eth1 00:B0:52:00:00:01 Request Session <br/> eth1 00:B0:52:BE:EF:03 Request Granted <br/> eth1 00:B0:52:00:00:01 Write abc.bin <br/> eth1 00:B0:52:BE:EF:03 Written <br/> eth1 00:B0:52:00:00:01 Commit Modules <br/> eth1 00:B0:52:BE:EF:03 Committed</p>

<p>The next example does the same thing but writes module file <b>def.bin</b> to remote device <b>00:B0:52:BA:BE:02</b>. The module identifier <b>0x4000</b> indicates that it is an <b>Advanced Power Management uC</b> module. The session identifier used is <b>0xA5A5A5A5</b>. The sub-module identifer defaults to <b>0x0000</b> because option <b>-s</b> is omitted.</p>

<p> <br/> # int6kmod -M def.bin -t 0x4000 -S A5A5A5A5 00:B0:52:BA:BE:02 <br/> eth1 00:B0:52:00:00:01 Request Session <br/> eth1 00:B0:52:BE:EF:03 Request Granted <br/> eth1 00:B0:52:00:00:01 Write abc.bin <br/> eth1 00:B0:52:BE:EF:03 Written <br/> eth1 00:B0:52:00:00:01 Commit Modules <br/> eth1 00:B0:52:BE:EF:03 Committed</p>

<p>The next example reads back the module written in the first example and saves it in file <b>zyx.bin</b>.</p>

<p> <br/> # int6kmod -m xyz.bin -t 0x1000 <br/> eth1 00:B0:52:00:00:01 Read zyx.bin <br/> eth1 00:B0:52:BE:EF:03 Read</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>int6kmdio</b>(<b>1</b>), <b>int6kmdio2</b>(<b>1</b>), <b>mdioblock</b>(<b>1</b>), <b>mdioblock2</b>(<b>1</b>), <b>mdiodump</b>(<b>1</b>), <b>mdiogen</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
