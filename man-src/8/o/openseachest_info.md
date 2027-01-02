---
title: "openSeaChest_Info(8)"
name: "openseachest_info"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_info/"
description: "openSeaChest_Info – manual page for openSeaChest_Info =========================================================================================="
---

<p>openSeaChest_Info – manual page for openSeaChest_Info ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_Info - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Info Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144115 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_Info [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_Info <b>--scan</b> openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>--showConcurrentRanges</b> openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>--deviceStatistics</b> openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>--smartAttributes</b> hybrid openSeaChest_Info <b>-d</b> /dev/sg&lt;#&gt; <b>--showSCSIDefects</b> g <b>--defectFormat</b> bfi</dd>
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
 
<dd>Run openSeaChest_Info in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_Info version and copyright information &amp; exit</dd>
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
<p><b>--csmiInfo</b></p>
<dl> 
 
<dd>Use this option to show some information reported by the CSMI compliant driver. This includes driver information, controller information, PHY information, SAS address, and SATA signature as they were reported by the driver. This information can be useful when troubleshooting CSMI system/driver compatibility issues.</dd>
</dl>
<p><b>--deviceStatistics</b></p>
<dl> 
 
<dd>Use this option to display the device statistics reported by the device. On SATA, this uses the Device Statistics log, and the notifications log (if DSN feature is supported) to display these statistics. On SAS, various log pages are read to collect a bunch of reported parameter information.</dd>
</dl>
<p><b>--showCDLSettings</b> [raw | json]</p>
<dl> 
 
<dd>Use this option to show the current CDL settings. Only drives supporting the CDL feature will show this data and only supported CDL settings will be shown. Output modes:</dd> 
 
<dd>raw - Show current CDL settings on screen. json - Create JSON file with current CDL settings.</dd> 
 
<dd>Time unit for time related fields in output are</dd> 
 
<dd>s - seconds ms - milliseconds us - microseconds 500 ns - 500 nanoseconds(SAS only) 10 ms - 10 milliseconds(SAS only) 500 ms - 500 milliseconds(SAS only)</dd>
</dl>
<p><b>--showConcurrentRanges</b></p>
<dl> 
 
<dd>Use this option to display the concurrent positioning ranges supported by a device. Concurrent positioning ranges are used to inform which actuator is used for a given range in LBA space.</dd>
</dl>
<p><b>--partitionInfo</b></p>
<dl> 
 
<dd>Use this option to look for a partition table and dump the list of partitions on a given disk. Currently only MBR and GPT partition tables are supported.</dd> 
 
<dd>SATA Only: ========= <b>--resetATAPhyEvents</b> (SATA Only)</dd> 
 
<dd>Use this option to reinitialize the SATA Phy event counters log page back to their default values. This can be useful when debugging cabling issues.</dd>
</dl>
<p><b>--resetDevStats</b> [ all | general | freefall | rotating | generr | temp | transport | ssd | zoned | cdl01 | cdl23 | vendor] (SATA Only)</p>
<dl> 
 
<dd>Use this option to reinitialize supported device statistics to their default values. Supported statistics are indicated in the output of the <b>--deviceStatistics</b> option. Arguments to this option can be used to reinitialize specific pages or all supported pages.</dd>
</dl>
<p><b>--showPhyEvents</b> (SATA Only)</p>
<dl> 
 
<dd>Use this option to display a SATA device's supported event counters.</dd>
</dl>
<dl> 
<dt><b>--smartAttributes</b> [raw | hybrid | analyzed]</dt> 
<dd>(SATA Only)</dd>
<dd>The drive will display its list of supported SMART attributes. Some attributes names are commonly standard and most others are vendor unique. In either case, the attribute thresholds are always vendor unique. Most attributes are informational and not used to determine a warranty return. Use the <b>--smartCheck</b> command to determine if one of the warranty attributes has been tripped. Seagate Support does not help to analyze SMART attributes. Output modes:</dd> 
 
<dd>raw - All hex output for those that need every single bit. hybrid - classic table view with some interpretation of some</dd></dl>
<dl> 
<dt>fields. Partial raw interpretation, but not all drive</dt> 
<dd>and firmware combinations are supported.</dd> 
<dt>analyzed - a full breakdown of all parts of each individual</dt> 
<dd>attribute's data. Full raw data interpretation only available on select devices.</dd>
<dd>NOTE: Migration to device statistics is recommended.</dd> 
 
<dd>SAS Only: ========= <b>--defectFormat</b> [ # | shortBlock | longBlock | xbfi | xchs | bfi | chs ] (SAS Only)</dd> 
 
<dd>This option set the format of the defects to output. Not all drives will support all defect modes! SSDs will only support block modes! Arguments: (name | #)</dd> 
 
<dd>shortBlock | 0 - show the defects in short block address mode (drives &lt; 32bit LBA) xbfi | 1 - show the defects in extended bytes from index mode xchs | 2 - show the defects in extended physical cylinder-head-sector mode longBlock | 3 - show the defects in long block address mode (drives &gt; 32bit LBA) bfi | 4 - show the defects in bytes from index mode chs | 5 - show the defects in physical cylinder-head-sector mode</dd></dl>
<dl> 
<dt><b>--showSCSIDefects</b> [ p | g | pg ]</dt> 
<dd>(SAS Only)</dd>
<dd>This option will display the SCSI defects on the screen. The arguments to this will tell whether to get the grown, primary, or primary and grown defects from the drive. Use the <b>--defectFormat</b> option to specify the mode to display the defects. If no mode is specified, physical cylinder-head-sector mode is assumed Arguments:</dd> 
 
<dd>p - use this option to pull and display the primary (factory) defects g - use this option to pull and display the grown (reallocated) defects</dd> 
 
<dd>The above options can be combined to pull and display both defect lists.</dd> 
 
<dd>openSeaChest_Info - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Info Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144115 User: current user</dd></dl>
<p>========================================================================================== Version Info for openSeaChest_Info:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_Info</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_Info</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_Info</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
