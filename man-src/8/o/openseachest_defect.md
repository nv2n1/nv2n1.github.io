---
title: "openSeaChest_Defect(8)"
name: "openseachest_defect"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_defect/"
description: "openSeaChest_Defect – manual page for openSeaChest_Defect =========================================================================================="
---

<p>openSeaChest_Defect – manual page for openSeaChest_Defect ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_Defect - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Defect Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144114 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_Defect [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_Defect <b>--scan</b> openSeaChest_Defect <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_Defect <b>-d</b> /dev/sg&lt;#&gt; <b>--reallocateBlocks</b> 123Fh,597,1467,0xA1295323</dd>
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
 
<dd>Run openSeaChest_Defect in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_Defect version and copyright information &amp; exit</dd>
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
<p><b>--errorLimit</b> [limit in number of LBAs]</p>
<dl> 
 
<dd>Use this option to specify a different error limit for a user generic or long generic read test or DST and Clean. This must be a number of</dd> 
 
<dd>logical LBAs to have errors. If a drive has multiple logical sectors per physical sector, this number will</dd> 
 
<dd>be adjusted for you to reflect the drive architecture.</dd>
</dl>
<p><b>--checkGrownListCount</b> [count to check]</p>
<dl> 
 
<dd>Use this option to check if the grown defect list count is greater than the provided value.</dd>
</dl>
<p><b>--checkPendingListCount</b> [count to check]</p>
<dl> 
 
<dd>Use this option to check if the pending defect list count is greater than the provided value. NOTE: This only works on SAS products that support the Pending Defects log page from SBC4 or later</dd>
</dl>
<p><b>--showPendingList</b></p>
<dl> 
 
<dd>Use this option to show the pending defect list as it is reported by the drive. NOTE: SBC4 pending log required for SAS support.</dd> 
 
<dd>SAS Only:</dd>
</dl>
<p><b>--defectFormat</b> [ # | shortBlock | longBlock | xbfi | xchs | bfi | chs ] (SAS Only)</p>
<dl> 
 
<dd>This option set the format of the defects to output. Not all drives will support all defect modes! SSDs will only support block modes! Arguments: (name | #)</dd> 
 
<dd>shortBlock | 0 - show the defects in short block address mode (drives &lt; 32bit LBA) xbfi | 1 - show the defects in extended bytes from index mode xchs | 2 - show the defects in extended physical cylinder-head-sector mode longBlock | 3 - show the defects in long block address mode (drives &gt; 32bit LBA) bfi | 4 - show the defects in bytes from index mode chs | 5 - show the defects in physical cylinder-head-sector mode</dd>
</dl>
<dl> 
<dt><b>--showSCSIDefects</b> [ p | g | pg ]</dt> 
<dd>(SAS Only)</dd>
<dd>This option will display the SCSI defects on the screen. The arguments to this will tell whether to get the grown, primary, or primary and grown defects from the drive. Use the <b>--defectFormat</b> option to specify the mode to display the defects. If no mode is specified, physical cylinder-head-sector mode is assumed Arguments:</dd> 
 
<dd>p - use this option to pull and display the primary (factory) defects g - use this option to pull and display the grown (reallocated) defects</dd> 
 
<dd>The above options can be combined to pull and display both defect lists.</dd></dl>
<dl> 
<dt><b>--reallocateBlocks</b> [address,address,...]</dt> 
<dd>(SAS Only)</dd>
<dd>This option will reallocate the specified LBAs on a SCSI device. Multiple LBAs can be specified by separating them with commas. For SATA and NVMe devices, this will be passed to a SCSI translator which will handle all translation of this command. Ex: <b>--reallocateBlocks</b> 123456,234567,345678</dd></dl>
<p>Data Destructive Commands =========================</p>
<p><b>--bytesToCorrupt</b> [# of bytes]</p>
<dl> 
 
<dd>Use this option to specify the number of data bytes to change when used with the <b>--corruptLBA</b> option.</dd>
</dl>
<p><b>--dstAndClean</b></p>
<dl> 
 
<dd>Runs DST, then checks for an error and repairs the error if possible. This continues until all errors reported by DST are fixed, or when the error limit is reached. The default limit is 50 errors.</dd>
</dl>
<p><b>--corruptLBA</b> [lba]</p>
<dl> 
 
<dd>Use this option to corrupt the data bytes of an LBA. The <b>--bytesToCorrupt</b> option can be used to specify the number of bytes to corrupt. If that option is not given, a default will be used that attempts to create a correctable error on the drive. This option can be used to create uncorrectable or correctable errors on a drive, depending on it's ECC algorithm and the number of corrupted data bytes.</dd>
</dl>
<p><b>--corruptRandomLBAs</b> [# of LBAs to corrupt]</p>
<dl> 
 
<dd>This option will corrupt the specified number of LBAs randomly on the device. The <b>--bytesToCorrupt</b> option can be used to specify the number of bytes to corrupt. If that option is not given, a default will be used that attempts to create a correctable error on the drive. This option can be used to create uncorrectable or correctable errors on a drive, depending on it's ECC algorithm and the number of corrupted data bytes.</dd>
</dl>
<p><b>--corruptRange</b> [# of LBAs]</p>
<dl> 
 
<dd>This option is used with the <b>--corruptLBA</b> option to corrupt a range of LBAs on the drive.</dd>
</dl>
<p><b>--disableReadUncorrectables</b></p>
<dl> 
 
<dd>Use this option to disable issuing read commands to the LBAs where errors are written. This option should only be used for debugging. When this option is used, the uncorrectable errors may not end up being logged in the Pending Defect List on the drive.</dd>
</dl>
<p><b>--flaggedUncorrectable</b></p>
<dl> 
 
<dd>Use this option to flag an uncorrectable error instead of creating a pseudo uncorrectable error with the <b>--psuedoUncorrectable</b> or <b>--randomUncorrectables</b> options. Error types:</dd>
</dl>
<dl> 
<dt>Pseudo - creates a pseudo uncorrectable error. The device</dt> 
<dd>will perform full error recovery and logging on failure.</dd> 
<dt>Flagged - flags an error. The device will not perform error</dt> 
<dd>recovery and will not log on failure.</dd>
</dl>
<p><b>--psuedoUncorrectable</b> [lba]</p>
<dl> 
 
<dd>Use this option to create a uncorrectable error at the specified LBA. Use <b>--uncorrectableRange</b> to specify a range. By default, pseudo uncorrectable errors will be created for the entire physical sector. Use the <b>--flaggedUncorrectable</b> option to flag errors instead. Flagged errors do not get logged or have any error processing when encountered.</dd>
</dl>
<p><b>--randomUncorrectables</b> [number of errors]</p>
<dl> 
 
<dd>Use this option to create a number of random uncorrectable LBAs on a drive.</dd>
</dl>
<p><b>--uncorrectableRange</b> [range]</p>
<dl> 
 
<dd>Use this option to specify a range of LBAs to create an uncorrectable error at. This option must be used with the <b>--psuedoUncorrectable</b> or <b>--flaggedUncorrectable</b> options so that a starting LBA is specified.</dd> 
 
<dd>openSeaChest_Defect - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Defect Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144114 User: current user</dd>
</dl>
<p>========================================================================================== Version Info for openSeaChest_Defect:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_Defect</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_Defect</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_Defect</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
