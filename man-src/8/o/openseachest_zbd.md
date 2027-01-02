---
title: "openSeaChest_ZBD(8)"
name: "openseachest_zbd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_zbd/"
description: "openSeaChest_ZBD – manual page for openSeaChest_ZBD =========================================================================================="
---

<p>openSeaChest_ZBD – manual page for openSeaChest_ZBD ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_ZBD - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_ZBD Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144118 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_ZBD [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_ZBD <b>--scan</b> openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--reportZones</b> all openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--reportZones</b> empty <b>--maxZones</b> 256 openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--openZone</b> <b>--zoneID</b> 16 openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--finishZone</b> <b>--zoneID</b> 16 openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--closeZone</b> <b>--zoneID</b> 16 openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--resetWritePointer</b> <b>--zoneID</b> 16 openSeaChest_ZBD <b>-d</b> /dev/sg&lt;#&gt; <b>--resetWritePointer</b> <b>--zoneID</b> all</dd>
</dl>
<p>Return codes ============</p>
<dl> 
 
<dd>Generic/Common exit codes 0 = No Error Found 1 = Error in command line options 2 = Invalid Device Handle or Missing Device Handle 3 = Operation Failure 4 = Operation not supported 5 = Operation Aborted 6 = File Path Not Found 7 = Cannot Open File 8 = File Already Exists 9 = Need Elevated Privileges 10 = Not enough resources 11 = Error Writing File 12 = Device not found when opening handle. 13 = Device not opened. Handle is busy. 14 = Insecure Directory to read or write file Anything else = unknown error</dd>
</dl>
<p>Utility Options ===============</p>
<p><b>--csmiIgnorePort</b> (Obsolete)</p>
<dl> 
 
<dd>This option is obsolete and will be removed in future versions.</dd>
</dl>
<p><b>--csmiUsePort</b> (Obsolete)</p>
<dl> 
 
<dd>This option is obsolete and will be removed in future versions.</dd>
</dl>
<p><b>--csmiVerbose</b> (Obsolete)</p>
<dl> 
 
<dd>This option is obsolete and will be removed in future versions.</dd>
</dl>
<p><b>--echoCommandLine</b></p>
<dl> 
 
<dd>Echo the command line entered into the utility on the screen.</dd>
</dl>
<p><b>--enableLegacyUSBPassthrough</b></p>
<dl> 
 
<dd>Only use this option on old USB or IEEE1394 (Firewire) products that do not otherwise work with the tool. This option will enable a trial and error method that attempts sending various ATA Identify commands through vendor specific means. Because of this, certain products that may respond in unintended ways since they may interpret these commands differently than the bridge chip the command was designed for.</dd>
</dl>
<p><b>--forceATA</b></p>
<dl> 
 
<dd>Using this option will force the current drive to be treated as a ATA drive. Only ATA commands will be used to talk to the drive.</dd>
</dl>
<dl> 
<dt><b>--forceATADMA</b></dt> 
<dd>(SATA Only)</dd>
<dd>Using this option will force the tool to issue SAT commands to ATA device using the protocol set to DMA whenever possible (on DMA commands). This option can be combined with <b>--forceATA</b></dd></dl>
<dl> 
<dt><b>--forceATAPIO</b></dt> 
<dd>(SATA Only)</dd>
<dd>Using this option will force the tool to issue PIO commands to ATA device when possible. This option can be combined with <b>--forceATA</b></dd></dl>
<dl> 
<dt><b>--forceATAUDMA</b></dt> 
<dd>(SATA Only)</dd>
<dd>Using this option will force the tool to issue SAT commands to ATA device using the protocol set to UDMA whenever possible (on DMA commands). This option can be combined with <b>--forceATA</b></dd></dl>
<p><b>--forceSCSI</b></p>
<dl> 
 
<dd>Using this option will force the current drive to be treated as a SCSI drive. Only SCSI commands will be used to talk to the drive.</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show utility options and example usage (this output you see now) Please report bugs/suggestions to seaboard@seagate.com. Include the output of <b>--version</b> information in the email.</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Display the Seagate End User License Agreement (EULA).</dd>
</dl>
<p><b>--modelMatch</b> [model Number]</p>
<dl> 
 
<dd>Use this option to run on all drives matching the provided model number. This option will provide a closest match although an exact match is preferred. Ex: ST500 will match ST500LM0001</dd>
</dl>
<p><b>--noBanner</b></p>
<dl> 
 
<dd>Use this option to suppress the text banner that displays each time openSeaChest is run.</dd>
</dl>
<p><b>--onlyFW</b> [firmware revision]</p>
<dl> 
 
<dd>Use this option to run on all drives matching the provided firmware revision. This option will only do an exact match.</dd>
</dl>
<p><b>--onlySeagate</b></p>
<dl> 
 
<dd>Use this option to match only Seagate drives for the options provided</dd>
</dl>
<p><b>-q</b>, <b>--quiet</b></p>
<dl> 
 
<dd>Run openSeaChest_ZBD in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_ZBD version and copyright information &amp; exit</dd>
</dl>
<p>Utility Arguments =================</p>
<p><b>-d</b>, <b>--device</b> [deviceHandle | all]</p>
<dl> 
 
<dd>Use this option with most commands to specify the device handle on which to perform an operation. Example: /dev/sg&lt;#&gt; CSMI device handles can be specified as &lt;error&lt;#&gt;&lt;#&gt;&lt;#&gt;&gt; To run across all devices detected in the system, use the &quot;all&quot; argument instead of a device handle. Example: <b>-d</b> all NOTE: The &quot;all&quot; argument is handled by running the</dd>
</dl>
<dl> 
<dt>specified options on each drive detected in the</dt> 
<dd>OS sequentially. For parallel operations, please use a script opening a separate instance for each device handle.</dd>
</dl>
<p><b>-F</b>, <b>--scanFlags</b> [option list]</p>
<dl> 
 
<dd>Use this option to control the output from scan with the options listed below. Multiple options can be combined.</dd>
</dl>
<dl> 
<dt>ata - show only ATA (SATA) devices</dt> 
<dd>usb - show only USB devices scsi - show only SCSI (SAS) devices nvme - show only NVMe devices interfaceATA - show devices on an ATA interface interfaceUSB - show devices on a USB interface interfaceSCSI - show devices on a SCSI or SAS interface interfaceNVME = show devices on an NVMe interface sd - show sd device handles sgtosd - show the sd and sg device handle mapping ignoreCSMI - do not scan for any CSMI devices allowDuplicates - allow drives with both CSMI and PD handles</dd>
<dd>to show up multiple times in the list</dd></dl>
<p><b>-i</b>, <b>--deviceInfo</b></p>
<dl> 
 
<dd>Show information and features for the storage device</dd>
</dl>
<p><b>--llInfo</b></p>
<dl> 
 
<dd>Dump low-level information about the device to assist with debugging.</dd>
</dl>
<p><b>-s</b>, <b>--scan</b></p>
<dl> 
 
<dd>Scan the system and list all storage devices with logical /dev/sg&lt;#&gt; assignments. Shows model, serial and firmware numbers. If your device is not listed on a scan immediately after booting, then wait 10 seconds and run it again.</dd>
</dl>
<p><b>-S</b>, <b>--Scan</b></p>
<dl> 
 
<dd>This option is the same as <b>--scan</b> or <b>-s</b>, however it will also perform a low level rescan to pick up other devices. This low level rescan may wake devices from low power states and may cause the OS to re-enumerate them. Use this option when a device is plugged in and not discovered in a normal scan. NOTE: A low-level rescan may not be available on all interfaces or all OSs. The low-level rescan is not guaranteed to find additional devices in the system when the device is unable to come to a ready state.</dd>
</dl>
<p><b>--SATInfo</b></p>
<dl> 
 
<dd>Displays SATA device information on any interface using both SCSI Inquiry / VPD / Log reported data (translated according to SAT) and the ATA Identify / Log reported data.</dd>
</dl>
<p><b>--testUnitReady</b></p>
<dl> 
 
<dd>Issues a SCSI Test Unit Ready command and displays the status. If the drive is not ready, the sense key, asc, ascq, and fru will be displayed and a human readable translation from the SPC spec will be displayed if one is available.</dd>
</dl>
<p><b>--fastDiscovery</b></p>
<dl> 
<dt>Use this option</dt> 
<dd>to issue a fast scan on the specified drive.</dd>
</dl>
<p><b>--closeZone</b></p>
<dl> 
 
<dd>Use this option to close a zone specified with the <b>--zoneID</b> option</dd>
</dl>
<p><b>--finishZone</b></p>
<dl> 
 
<dd>Use this option to finish a zone specified with the <b>--zoneID</b> option</dd>
</dl>
<p><b>--maxZones</b> [count]</p>
<dl> 
 
<dd>Use this option to set a maximum number of zones to display with the <b>--reportZones</b> option.</dd>
</dl>
<p><b>--openZone</b></p>
<dl> 
 
<dd>Use this option to open a zone specified with the <b>--zoneID</b> option</dd>
</dl>
<p><b>--reportZones</b> [all | empty | implicitOpen | explicitOpen | closed |</p>
<dl> 
 
<dd>full | readOnly | offline | resetRecommended | nonSeqResourceAvailable | allNonWP]</dd> 
 
<dd>Use this option to display the zones of a specific type, where they start, the length of the zones, and where the write pointer is at. Combine this option with <b>--zoneID</b> and <b>--maxZones</b> To show a different list/subset of the zones on the drive. Ex: <b>--reportZones</b> empty <b>--zoneID</b> 123456 <b>--maxZones</b> 30 *all - show all zones *empty - show only empty zones *implicitOpen - show only implicitly opened zones *explicitOpen - show only explicitly opened zones *closed - show only closed zones *full - show only full zones *readOnly - show only read only zones *offline - show only offline zones *resetRecommended - show only zones that have the reset recommended bit set *nonSeqResourceAvailable - show only zones with a non sequential access resource available *allNonWP - show all non-write pointer zones.</dd>
</dl>
<p><b>--resetWritePointer</b></p>
<dl> 
 
<dd>Use this option to reset a write pointer at the zone specified with the <b>--zoneID</b> option</dd>
</dl>
<p><b>--zoneID</b> [LBA/zone ID | all]</p>
<dl> 
 
<dd>Use this option to specify a zone ID for use with other options such as <b>--reportZones</b>, <b>--closeZone</b>, <b>--finishZone</b>, <b>--openZone</b>, <b>--resetWritePointer</b>. A zone ID is an LBA at the start of a specified zone. Use &quot;all&quot; with the options listed above to apply an action to all zones on the device.</dd> 
 
<dd>openSeaChest_ZBD - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_ZBD Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144118 User: current user</dd>
</dl>
<p>========================================================================================== Version Info for openSeaChest_ZBD:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_ZBD</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_ZBD</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_ZBD</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
