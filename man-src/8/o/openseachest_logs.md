---
title: "openSeaChest_Logs(8)"
name: "openseachest_logs"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_logs/"
description: "openSeaChest_Logs – manual page for openSeaChest_Logs =========================================================================================="
---

<p>openSeaChest_Logs – manual page for openSeaChest_Logs ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_Logs - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Logs Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144116 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_Logs [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_Logs <b>--scan</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--farm</b> <b>--outputPath</b> logs <b>--logMode</b> pipe openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--farmCombined</b> <b>--logTransferLength</b> 64KiB <b>--logMode</b> bin openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--deviceStatistics</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--listSupportedLogs</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--pullLog</b> C6h openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--pullLog</b> 0Dh <b>--pullSubpage</b> 01h <b>--logMode</b> bin openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--listErrorHistoryIDs</b> openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--pullErrorHistoryID</b> 30 <b>--logMode</b> bin openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> host openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> ctrl openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> current openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> saved openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> host <b>--telemetryDataArea</b> 2 openSeaChest_Logs <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> current <b>--telemetryDataArea</b> 4</dd>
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
<p><b>--outputPath</b> [folder]</p>
<dl> 
 
<dd>To set a path to the directory/folder where all logs should be created. The directory/folder must already exist with write permissions If this option is not used, logs are created in the current working folder</dd>
</dl>
<p><b>-q</b>, <b>--quiet</b></p>
<dl> 
 
<dd>Run openSeaChest_Logs in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_Logs version and copyright information &amp; exit</dd>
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
<p><b>--deviceStatisticsLog</b></p>
<dl> 
 
<dd>This option will pull the Device Statistics Log from a device.</dd>
</dl>
<p><b>--farm</b></p>
<dl> 
 
<dd>Pull the Seagate Field Accessible Reliability Metrics (FARM) Log from the specified drive. Saves the binary logs to the current directory as &lt;serialnumber&gt;FARM&lt;date and time&gt;.bin (as default)</dd>
</dl>
<p><b>--farmCombined</b></p>
<dl> 
 
<dd>Pull the Seagate Combined Field Accessible Reliability Metrics (FARM) Log from the specified drive. This log contains a combination of all FARM Sub Log Pages in a single Log File.Saves the binary logs to the current directory as &lt;serialnumber&gt;FARMC&lt;date and time&gt;.FRMC</dd>
</dl>
<p><b>--getTelemetry</b> [host | current || ctrl | saved]</p>
<dl> 
 
<dd>Use this option to get the Telemetry data for a device. This log is also known as the internal status log on SATA and SAS devices. Use the <b>--getTelemetry</b> option to control the amount of data collected.</dd>
</dl>
<dl> 
<dt>Supported Modes:</dt> 
<dd>host - get Host initiated Telemetry on NVMe (same as &quot;current&quot;) ctrl - get Controller initiated Telemetry on NVMe (Same as &quot;saved&quot; current - get the current internal status log on SAS/SATA saved - get the saved internal status log on SAS/SATA</dd>
</dl>
<p><b>--listSupportedLogs</b></p>
<dl> 
 
<dd>Displays a list of all supported logs by this device type.</dd>
</dl>
<dl> 
<dt><b>--logLength</b> [length in bytes]</dt> 
<dd>(NVMe Only)</dd>
<dd>Use this option to specify the total length of a log to retrieve from a device. This is required for NVMe logs not part of the standards or not currently known by this utility in order to retrieve all the data. The following post fixes are allowed for specifying a transfer length:</dd></dl>
<dl> 
<dt>BLOCKS or SECTORS - used to specify a transfer length</dt> 
<dd>in device in 512Byte blocks/sectors</dd> 
<dt>KB - length in kilobytes (val * 1000)</dt> 
<dd>KiB - length in kibibytes (val * 1024) MB - length in megabytes (val * 1000000) MiB - length in mebibytes (val * 1048576)</dd>
</dl>
<p><b>--logMode</b> [mode]</p>
<dl> 
 
<dd>Sets the mode to pull the log. Use this option with <b>--pullLog</b> to set the desired mode</dd>
</dl>
<dl> 
<dt>raw - Pulls log &amp; prints it to the</dt> 
<dd>screen as stdout.</dd> 
<dt>bin - Pulls log &amp; saves it to</dt> 
<dd>a timestamped binary file. (default)</dd> 
<dt>pipe - Pulls log, prints it to the</dt> 
<dd>screen as stdout &amp; send the result to openSeaChest_LogParser. (available for FARM only)</dd>
</dl>
<p><b>--logTransferLength</b> [length in bytes]</p>
<dl> 
 
<dd>Use this option to specify the data transfer length for a log transfer. Larger transfer sizes may speed up log retrieval at the loss of compatibility. The following post fixes are allowed for specifying a transfer length:</dd>
</dl>
<dl> 
<dt>BLOCKS or SECTORS - used to specify a transfer length</dt> 
<dd>in device in 512Byte blocks/sectors</dd> 
<dt>KB - length in kilobytes (val * 1000)</dt> 
<dd>KiB - length in kibibytes (val * 1024) MB - length in megabytes (val * 1000000) MiB - length in mebibytes (val * 1048576)</dd>
<dd>ATA drives must be given a value in 512B increments. Warning: Specifying a large size may result in failures due to OS, driver, or HBA/bridge specific limitations.</dd></dl>
<p><b>--pullLog</b> [Log Number]</p>
<dl> 
 
<dd>Pulls specific log number from the device [Log Number] is required argument &amp; can be passed as an decimal or hex value. WARNING: Vendor Unique Logs pulled using this option</dd>
</dl>
<dl> 
<dt>may not be valid due to unknown vendor unique</dt> 
<dd>bits in ATA/SCSI/NVMe etc. command fields.</dd>
</dl>
<p><b>--selfTestLog</b></p>
<dl> 
 
<dd>This option will pull the self test results log from a device. On ATA drives, this will pull the extended SMART self tests result log when it is supported by the device.</dd>
</dl>
<p><b>--telemetryDataArea</b> [1 | 2 | 3 | 4 (SAS only)]</p>
<dl> 
 
<dd>This is a sub-command which defines the amount of data collected by the <b>--getTelemetry</b> option. Data Area 3 is assumed if this option is not used.</dd> 
 
<dd>Supported Data Areas: 1 - get minimal telemetry data (data set 1) 2 - get additional/medium telemetry data (data set 2) 3 - get additional/large telemetry data (data set 3) (default) 4 - get additional/x-large telemetry data (data set 4) (SAS only)</dd> 
 
<dd>SATA Only:</dd>
</dl>
<dl> 
<dt><b>--identifyDataLog</b></dt> 
<dd>(SATA only)</dd>
<dd>This option will pull the Identify Device data log from an ATA drive.</dd></dl>
<dl> 
<dt><b>--SATAFarmCopyType</b> [ disc | flash ]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to provide copy type while extracting FARM copy type with <b>--farmCombined</b> option. The default mode is &quot;disc&quot;</dd></dl>
<dl> 
<dt>disc - Pull Disc copy of SATA Farm logs.</dt> 
<dd>flash - Pull Flash copy of SATA Farm logs.</dd> 
<dt><b>--SATAPhyCntLog</b></dt> 
<dd>(SATA only)</dd>
<dd>This option will pull the SATA Phy Event Counters log from a SATA drive.</dd> 
 
<dd>SAS Only:</dd></dl>
<dl> 
<dt><b>--listErrorHistoryIDs</b></dt> 
<dd>(SAS Only)</dd>
<dd>Displays a list of all supported error history buffer IDs supported by the device.</dd></dl>
<dl> 
<dt><b>--pullErrorHistoryID</b> [Buffer ID]</dt> 
<dd>(SAS Only)</dd>
<dd>Pulls specific error history buffer ID from the device [Buffer ID] is required argument &amp; can be passed as an decimal or hex value. WARNING: Vendor Unique Logs pulled using this option</dd></dl>
<dl> 
<dt>may not be valid due to unknown vendor unique</dt> 
<dd>bits in ATA/SCSI/NVMe etc. command fields.</dd> 
<dt><b>--infoExceptionsLog</b></dt> 
<dd>(SAS only)</dd>
<dd>This option will pull the SCSI Informational Exceptions log page from a SCSI device.</dd></dl>
<dl> 
<dt><b>--pullSubpage</b> [Subpage Number]</dt> 
<dd>(SAS Only)</dd>
<dd>Use this option with the <b>--pullLog</b> option to specify a log subpage to pull. Use this for SCSI Logs. [Subpage Number] can be passed as an decimal or hex value. WARNING: Vendor Unique Logs pulled using this option</dd></dl>
<dl> 
<dt>may not be valid due to unknown vendor unique</dt> 
<dd>bits in ATA/SCSI/NVMe etc. command fields.</dd>
<dd>openSeaChest_Logs - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Logs Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144116 User: current user</dd></dl>
<p>========================================================================================== Version Info for openSeaChest_Logs:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_Logs</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_Logs</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_Logs</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
