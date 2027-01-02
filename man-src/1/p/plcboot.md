---
title: "plcboot(1)"
name: "plcboot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcboot/"
description: "plcboot – Qualcomm Atheros Panther/Lynx Powerline Device Bootstrapper"
---

<p>plcboot – Qualcomm Atheros Panther/Lynx Powerline Device Bootstrapper</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcboot [options] -N file -P file [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Download and start runtime firmware on a local powerline device when it is in bootloader mode. A powerline device enters bootloader mode if it has not flash memory or cannot load firmware from flash memory for some reason. You can use this progrm to start the device and then, optionally, permanently write a softloader, parameters and firmware into flash memory.</p>

<p>Qualcomm Atheros introduced new boot methods with the <b>Lightning</b> chipset and new file formats and flash methods with the <b>Panther</b> chipset. This program supports the newer formats and methods. It does not support the older formats and methods. See programs <b>int6kboot</b> or <b>ampboot</b> to initialize earlier chipsets.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. Normally, status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>F</b>[<b>F</b>]</dt> 
<dd>Flash or Force Flash NVRAM using either VS_MOD_NVM or VS_MODULE_OPERATION. Adding a second <b>F</b> here or another -<b>F</b> anywhere on the command line will <b>force-flash</b> a blank or corrupted NVRAM. Firmware loaded from NVRAM may treat force-flash as an error, depending of the firmware version.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>N </b><i>filename</i></dt> 
<dd>The file containing the firmware chain used to boot and flash the device. This option and argument are required when booting or flashing a device but may appear anywhere on the command line. Invalid image files will be rejected. No assumptions are made about this file based on filename and no filename conventions are enforced.  </dd> 
<dt>-<b>P </b><i>filename</i></dt> 
<dd>The file containing the firmware chain used to boot and flash the device. This option and argument are required when booting or flashing a device but may appear anywhere on the command line. Invalid image files will be rejected. No assumptions are made about this file based on filename and no filename conventions are enforced.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>S </b><i>filename</i></dt> 
<dd>The file containing the softloader chain used to flash the device. On prior versions of plcboot, the presence of this option indicated that flash memory should be programmed but that is no longer the case. You must now specify bot this option and option <b>-F</b> in order to program flash memory. This option and argument are required when flashing a device but may appear anywhere on the command line. Invalid image files will be rejected. No assumptions are made about this file based on filename and no filename conventions are enforced.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Prints additional information on stdout. In particular, this option dumps outgoing Ethernet packets on stdout.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The Ethernet hardware address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. as explained in the <b>DEVICES</b> section.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline device addresses are 12 hexadecimal digits in upper, lower or mixed case. Individual octets may be separated by colons, for clarity, but colons are not required. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>A <b>local</b> device is any Atheros Powerline Device connected directly to a host Ethernet interface. A <b>remote</b> device is any Atheros Powerline Device at the far end of a powerline connection. A <b>foreign</b> device is any powerline device not manufactured by Atheros.</p>

<p>Common device addresses have symbolic names that can be used in place of the actual address value. The following symbolic addresses are recognized by this program and most other toolkit programs.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Equivalent to &quot;broadcast&quot;, described next.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign will respond to this address.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices will respond to this address but remote and foreign devices will not.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for technical information. See the Qualcomm Atheros Powerline Toolkit Online Documetation for practical information and examples.</p>
 <h2>EXAMPLES</h2>
<p>This example boots a powerline device by downloading runtime parameters and firmware then starting firmware execution. The actual boot method used will depend on the file formats and powerline device type detected by the program. The output shown here is typical for panther and lynx chipsets. Option <b>-P</b> and <b>-N</b> are required but their order is not important. Tne MAC address may be omitted beccause it will default to 00:B0:52:00:00:01 which is also the default bootloader device address. On completion, runtime firmware is executing in SDRAM but flash memory has not been programmed. If This operation is common for flash-less devices. If we reset the device at this point then it will return to bootloader mode.</p>

<p> <br/> # plcboot -P AR7420.pib -N AR7400.nvm <br/> eth1 00:B0:52:00:00:01 BootLoader is running <br/> eth1 00:B0:52:00:00:01 Write AR7420.nvm (1) (0x00000040:6212) <br/> eth1 00:B0:52:00:00:01 Start AR7420.nvm (1) (0x000000C0) <br/> eth1 00:B0:52:00:00:01 Write AR7420.pib (1) (0x00200000:10904) <br/> eth1 00:B0:52:00:00:01 Write AR7420.nvm (5) (0x002B610C:281252) <br/> eth1 00:B0:52:00:00:01 Start AR7420.nvm (5) (0x002B64FC) <br/> eth1 00:B0:52:BA:BE:88 MAC-QCA7420ES-0.9.0.278-0-20110914-INTERNAL is running</p>

<p>The next example boots a device, as before, then flashes the same parameters and firmware into non-volatile memory attached to the device. Observe that a softloader is required and will be written to flash memory before runtime parameters and firmware. The softloader need only be written once when first programming a blank flash memory. Option <b>-FF</b> is optional but permitted for backward compatibility with programs <b>ampboot</b> and <b>int6kboot</b>.</p>

<p> <br/> # plcboot -P AR7420.pib -N AR7400.nvm -S AR7420-softloader.nvm -FF <br/> eth1 00:B0:52:00:00:01 Write AR7420.nvm (1) (00000040:6212) <br/> eth1 00:B0:52:00:00:01 Start AR7420.nvm (1) (000000C0) <br/> eth1 00:B0:52:00:00:01 Write AR7420.pib (1) (00200000:11692) <br/> eth1 00:B0:52:00:00:01 Write AR7420.nvm (5) (002B6A4C:282444) <br/> eth1 00:B0:52:00:00:01 Start AR7420.nvm (5) (002B6E3C) <br/> eth1 00:B0:52:00:00:06 MAC-QCA7420ES-1.0.0.280-00-20110923-ALPHA is running <br/> eth1 00:B0:52:00:00:06 Start Session <br/> eth1 00:B0:52:00:00:06 Flash AR7420-softloader.nvm <br/> eth1 00:B0:52:00:00:06 Close Session <br/> eth1 00:B0:52:00:00:06 Start Session <br/> eth1 00:B0:52:00:00:06 Flash AR7420.pib <br/> eth1 00:B0:52:00:00:06 Flash AR7420.nvm <br/> eth1 00:B0:52:00:00:06 Close Session</p>
 <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros firmware file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change firmware file structure or content or change the name or behavior of any program that inspects or changes firmware files, in future software releases without any obligation to notify or compensate users of such programs. Qualcomm Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Aualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>ampboot</b>(<b>1</b>), <b>amptool</b>(<b>1</b>), <b>chknvm</b>(<b>1</b>), <b>chkpib</b>(<b>1</b>), <b>int6kboot</b>(<b>1</b>), <b>modpib</b>(<b>1</b>), <b>plctool</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
