---
title: "ampboot(1)"
name: "ampboot"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ampboot/"
description: "ampboot – Qualcomm Atheros AR7x00 Powerline Device Bootstrapper"
---

<p>ampboot – Qualcomm Atheros AR7x00 Powerline Device Bootstrapper</p>
 <h2>SYNOPSIS</h2>
<pre><code>ampboot [options] -N file -P file [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Download and start runtime firmware on a local powerline device when it is in bootloader mode. A device remains in bootloader mode when it cannot load firmware from flash memory for some reason. This can happen if the device has no flash memory or the flash memory is either blank or corrupted. You can use this progrm to start a device or start the device and then, once runtime firmware starts, program flash memory.</p>

<p>The bootloader only recognizes a subset of Atheros message types. This program uses that subset to write runtime firmware and parameters into SDRAM then start firmware execution. Optionally, it can proceed to download the same firmware and parameters again and commit them to flash memory.</p>

<p>Starting a device is a three phase operation. The first phase writes an SDRAM configuration program into TCM and executes it. The second phase writes runtime firmware and parameters as images into SDRAM. The third phase starts firmware execution. Once the runtime firmware starts, the device is operational.</p>

<p>Flashing a device is a two phase operation. The first phase downloads runtime firmare and parameters under firmware control into scratch buffers. The second phase instructs the firmware to write the scratch buffers to flash memory and reboot the device. After flashing the device is self-sustaining.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>F</b>[<b>F</b>]</dt> 
<dd>Write previously downloaded MAC and PIB to NVRAM using VS_MOD_NVM. Adding a second <b>F</b> here or another -<b>F</b> anywhere on the command line will <b>force-flash</b> a blank or corrupted NVRAM. Firmware loaded from NVRAM will treat force-flash as an error. This option can be used to create factory settings but cannot be used to change them once created. Subsequent use creates and updates operational settings that can be erased using a factory reset.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>N </b><i>filename</i></dt> 
<dd>Read the named NVM file and write it to the device. This option and argument are required. Any file having an invalid NVM file format will be rejected. No assumptions are made based on filename and no filename conventions are enforced.  </dd> 
<dt>-<b>P </b><i>filename</i></dt> 
<dd>Read the named PIB file and write it to the device. This option and argument are required. Any file having an invalid PIB file format will be rejected. No assumptions are made based on filename and no filename conventions are enforced.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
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
<p>The -<b>N</b> and -<b>P</b> options are always required. Their order is not important. Tne MAC address is not needed because devices default to address 00:B0:52:00:00:01 (the program default address) in bootloader mode. Once this operation completes, firmware is running in SDRAM but the NVRAM, if present, has not been programmed. This operation is common for flash-less devices. If we reset the device at this point then the device will return to bootloader mode.</p>

<p> <br/> ampboot -N test.nvm -P test.pib <br/> # eth0 00:B0:52:00:00:01 Write SDRAM Configuration <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Write to device memory <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Write to device memory <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Start Firmware <br/> # eth0 00:B0:52:00:00:01 Started.</p>

<p>The next example does the same thing but performs the extra steps needed to program NVRAM. It first downloads the firmware image from file <b>test.nvm</b> and the parameter block image from file <b>test.pib</b> using VS_WR_MEM then starts firmware execution using VS_ST_MAC. Once runtime firmware has started, it downloads the same firmware image and parameter block image (again) using VS_WR_MOD and commits them to NVRAM using VS_MOD_NVM.</p>

<p> <br/> ampboot -N test.nvm -P test.pib -F <br/> # eth0 00:B0:52:00:00:01 Write SDRAM Configuration <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Write to device memory <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Write to device memory <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Start Firmware <br/> # eth0 00:B0:52:00:00:01 Started. <br/> # eth0 00:B0:52:00:00:01 Write MAC as module <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Write PIB as module <br/> # eth0 00:B0:52:00:00:01 Written. <br/> # eth0 00:B0:52:00:00:01 Flash Device <br/> # eth0 00:B0:52:00:00:01 Flashed.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>amptool</b>(<b>1</b>), <b>chknvm</b>(<b>1</b>), <b>chkpib</b>(<b>1</b>), <b>modpib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
