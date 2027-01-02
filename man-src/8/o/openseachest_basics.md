---
title: "openSeaChest_Basics(8)"
name: "openseachest_basics"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_basics/"
description: "openSeaChest_Basics – manual page for openSeaChest_Basics =========================================================================================="
---

<p>openSeaChest_Basics – manual page for openSeaChest_Basics ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_Basics - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Basics Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144113 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_Basics [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_Basics <b>--scan</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--smartCheck</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--shortDST</b> <b>--poll</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--abortDST</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--checkPowerMode</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--spinDown</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--testUnitReady</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--smartAttributes</b> hybrid openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--showConcurrentRanges</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--readyLED</b> info openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--readyLED</b> on openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--phySpeed</b> 2 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--phySpeed</b> 3 <b>--sasPhy</b> 1 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--readLookAhead</b> info openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--readLookAhead</b> enable openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--writeCache</b> info openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--writeCache</b> disable openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--downloadFW</b> firmwareFile.bin openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--downloadFW</b> firmwareFile.bin <b>--downloadMode</b> deferred <b>--activateFW</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--displayLBA</b> 1000 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--overwrite</b> 0 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--overwrite</b> 1000 <b>--overwriteRange</b> 2000 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--overwrite</b> 0 <b>--hours</b> 1 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--trim</b> 0 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--trim</b> 1000 <b>--trimRange</b> 2000 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--provision</b> 134217728 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--setMaxLBA</b> 134217728 openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--setMaxLBA</b> 134217728 <b>--changeIdString</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--restoreMaxLBA</b> openSeaChest_Basics <b>-d</b> /dev/sg&lt;#&gt; <b>--capacityModelNumberMapping</b></dd>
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
<p><b>--hideLBACounter</b></p>
<dl> 
 
<dd>Use this option to suppress the output from options that show LBA counters without turning off all output to the screen.</dd>
</dl>
<p><b>--hours</b> [hours]</p>
<dl> 
 
<dd>Use this option to specify a time in hours for a timed operation to run.</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Display the Seagate End User License Agreement (EULA).</dd>
</dl>
<p><b>--modelMatch</b> [model Number]</p>
<dl> 
 
<dd>Use this option to run on all drives matching the provided model number. This option will provide a closest match although an exact match is preferred. Ex: ST500 will match ST500LM0001</dd>
</dl>
<p><b>--minutes</b> [minutes]</p>
<dl> 
 
<dd>Use this option to specify a time in minutes for a timed operation to run.</dd>
</dl>
<p><b>--onlyFW</b> [firmware revision]</p>
<dl> 
 
<dd>Use this option to run on all drives matching the provided firmware revision. This option will only do an exact match.</dd>
</dl>
<p><b>--noTimeLimit</b></p>
<dl> 
 
<dd>Use with utility command arguments which have a built in timeout value. For example, <b>--shortDST</b> has a 10 minute default timeout. In some cases a good drive may need more time to complete the test due to other legitimate system activity.</dd>
</dl>
<p><b>--noBanner</b></p>
<dl> 
 
<dd>Use this option to suppress the text banner that displays each time openSeaChest is run.</dd>
</dl>
<p><b>--onlySeagate</b></p>
<dl> 
 
<dd>Use this option to match only Seagate drives for the options provided</dd>
</dl>
<p><b>-q</b>, <b>--quiet</b></p>
<dl> 
 
<dd>Run openSeaChest_Basics in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>--seconds</b> [seconds]</p>
<dl> 
 
<dd>Use this option to specify a time in seconds for a timed operation to run.</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_Basics version and copyright information &amp; exit</dd>
</dl>
<p>Utility Arguments =================</p>
<p><b>-s</b>, <b>--scan</b></p>
<dl> 
 
<dd>Scan the system and list all storage devices with logical /dev/sg&lt;#&gt; assignments. Shows model, serial and firmware numbers. If your device is not listed on a scan immediately after booting, then wait 10 seconds and run it again.</dd>
</dl>
<p><b>-F</b>, <b>--scanFlags</b> [option list]</p>
<dl> 
 
<dd>Use this option to control the output from scan with the options listed below. Multiple options can be combined.</dd>
</dl>
<dl> 
<dt>ata - show only ATA (SATA) devices</dt> 
<dd>usb - show only USB devices scsi - show only SCSI (SAS) devices nvme - show only NVMe devices interfaceATA - show devices on an ATA interface interfaceUSB - show devices on a USB interface interfaceSCSI - show devices on a SCSI or SAS interface interfaceNVME = show devices on an NVMe interface sd - show sd device handles sgtosd - show the sd and sg device handle mapping ignoreCSMI - do not scan for any CSMI devices allowDuplicates - allow drives with both CSMI and PD handles</dd>
<dd>to show up multiple times in the list</dd></dl>
<p><b>-S</b>, <b>--Scan</b></p>
<dl> 
 
<dd>This option is the same as <b>--scan</b> or <b>-s</b>, however it will also perform a low level rescan to pick up other devices. This low level rescan may wake devices from low power states and may cause the OS to re-enumerate them. Use this option when a device is plugged in and not discovered in a normal scan. NOTE: A low-level rescan may not be available on all interfaces or all OSs. The low-level rescan is not guaranteed to find additional devices in the system when the device is unable to come to a ready state.</dd>
</dl>
<p><b>-d</b>, <b>--device</b> [deviceHandle | all]</p>
<dl> 
 
<dd>Use this option with most commands to specify the device handle on which to perform an operation. Example: /dev/sg&lt;#&gt; CSMI device handles can be specified as &lt;error&lt;#&gt;&lt;#&gt;&lt;#&gt;&gt; To run across all devices detected in the system, use the &quot;all&quot; argument instead of a device handle. Example: <b>-d</b> all NOTE: The &quot;all&quot; argument is handled by running the</dd>
</dl>
<dl> 
<dt>specified options on each drive detected in the</dt> 
<dd>OS sequentially. For parallel operations, please use a script opening a separate instance for each device handle.</dd>
</dl>
<p><b>-i</b>, <b>--deviceInfo</b></p>
<dl> 
 
<dd>Show information and features for the storage device</dd>
</dl>
<p><b>--llInfo</b></p>
<dl> 
 
<dd>Dump low-level information about the device to assist with debugging.</dd>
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
<p><b>--capacityModelNumberMapping</b></p>
<dl> 
 
<dd>Use this option to display the capacity model number mapping TBD</dd>
</dl>
<p><b>--changeIdString</b></p>
<dl> 
 
<dd>Use this option to change ID string according to capacity - model number mapping. Need to use together with <b>--setMaxLBA</b> or <b>--restoreMaxLBA</b></dd>
</dl>
<p><b>--checkPowerMode</b></p>
<dl> 
 
<dd>Get the current power mode of a drive. On SCSI devices, this will only work if the drive has transitioned from active state to another state.</dd>
</dl>
<p><b>--displayLBA</b> [LBA]</p>
<dl> 
 
<dd>This option will read and display the contents of the specified LBA to the screen. The display format is hexadecimal with an ASCII translation on the side (when available).</dd>
</dl>
<p><b>--activateFW</b></p>
<dl> 
 
<dd>Use this option to issue the command to activate code that was sent to the drive using a deferred download command. This will immediately activate the new code on the drive. You can use this along with a <b>--downloadFW</b> &amp; <b>--downloadMode</b> to automatically issue the activate command after the download has completed.</dd>
</dl>
<dl> 
<dt>WARNING: Firmware activation may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--downloadFW</b> [firmware_filename]</p>
<dl> 
 
<dd>Download firmware to a Seagate storage product. Use only device manufacturer authorized firmware data files which are designated for the specific model drive. Improper use of this option may harm a device and or its data. You may specify the path (without spaces) if the firmware data file is in a different location. This option will use auto mode by default to choose the best method for updating the drive firmware. Use the <b>--downloadMode</b> option to specify a different download mode.</dd>
</dl>
<dl> 
<dt>WARNING: Firmware updates may affect all LUNs/namespaces</dt> 
<dd>for devices with multiple logical units or namespaces.</dd>
</dl>
<p><b>--downloadMode</b> [ auto | full | segmented | deferred | deferred+activate ]</p>
<dl> 
 
<dd>Use this option along with the <b>--downloadFW</b> option to set the firmware download mode. Supported Modes:</dd>
</dl>
<dl> 
<dt>auto - automatically determines the best mode to use to</dt> 
<dd>perform the firmware update.</dd> 
<dt>full - performs a download in one large</dt> 
<dd>transfer to the device.</dd> 
<dt>segmented - downloads the firmware in multiple</dt> 
<dd>segments to the device. (Most compatible)</dd> 
<dt>deferred - performs a segmented download to the</dt> 
<dd>device, but does not activate the new firmware until a powercycle or activate command is sent.</dd> 
<dt>deferred+activate - performs a deferred download and</dt> 
<dd>automatically acitvates it for you. Similar to how a segmented download works but uses a separate activate command. This is the recommended mode that &quot;auto&quot; will select when possible for maximum compatibility with Windows 10 and later operating systems.</dd> 
<dt>WARNING: Firmware Updates may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--fwdlIgnoreFinalSegment</b></p>
<dl> 
 
<dd>This option should only be used when performing firmware updates on legacy products. What this does is it ignores a failing error code from the OS on the final segment of a firmware update, but this update is actually successful. This is needed to workaround hardware or firmware limitations that were present in some old products.</dd>
</dl>
<p><b>--shortDST</b></p>
<dl> 
 
<dd>Execute a short diagnostic drive self test. This test can take up to 2 minutes to complete. Use the <b>--poll</b> argument to make this operation poll for progress until complete. Use the <b>--progress</b> dst command to check on the completion percentage (%) and test result. NOTE: Short DST may take longer if there is other disk usage while the DST is running. If the DST takes longer than 10 minutes it will automatically be aborted while polling for progress. To override this behavior, use the <b>--noTimeLimit</b> option.</dd>
</dl>
<p><b>--poll</b></p>
<dl> 
 
<dd>Use this option to cause another operation to poll for progress until it has completed. This argument does not return to the command prompt and prints ongoing completion percentages (%)</dd>
</dl>
<dl> 
<dt>the final test result.</dt> 
<dd>Full drive procedures will take a</dd> 
<dt>very long time.</dt> 
<dd>Used with <b>--sanitize</b>, or <b>--writeSame</b> (SATA).</dd>
</dl>
<p><b>--progress</b> [dst]</p>
<dl> 
 
<dd>Get the progress for a test that was started quietly without the polling option (default). You must specify a test you wish to get progress from. Ex: &quot;--progress dst&quot; or &quot;--progress sanitize&quot; The progress counts up from 0% to 100%.</dd>
</dl>
<p><b>--abortDST</b></p>
<dl> 
 
<dd>Abort a diagnostic Drive Self Test that is in progress.</dd>
</dl>
<p><b>--phySpeed</b> [0 | 1 | 2 | 3 | 4 | 5]</p>
<dl> 
 
<dd>Use this option to change the PHY speed to a new maximum value. On SAS, this option will set all phys to the specified speed unless the <b>--sasPhy</b> option is given to select a specific phy. 0 - allow full negotiation (default drive behavior) 1 - allow negotiation up to 1.5Gb/s 2 - allow negotiation up to 3.0Gb/s 3 - allow negotiation up to 6.0Gb/s 4 - allow negotiation up to 12.0Gb/s (SAS Only) 5 - allow negotiation up to 22.5Gb/s (SAS Only)</dd> 
 
<dd>NOTE: SATA phy speed changes are only available on Seagate drives.</dd>
</dl>
<dl> 
<dt>WARNING: Check the minimum phy speed supported by your adapter before</dt> 
<dd>using this option. A phy speed below the adapter's capability will result in the drive not being seen by the adapter or the OS.</dd> 
<dt>WARNING: Changing Phy speed may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--readLookAhead</b> [info | enable | disable]</p>
<dl> 
 
<dd>Use this option to enable or disable read look-ahead support on a drive. Use the &quot;info&quot; argument to get the current status of the read look ahead feature.</dd>
</dl>
<dl> 
<dt>WARNING: Changing Read look-ahead may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--restoreMaxLBA</b></p>
<dl> 
 
<dd>Restore the max accessible address of your drive to its native size. A power cycle is required after this command before setting a new max LBA.</dd>
</dl>
<p><b>--setMaxLBA</b> newMaxLBA</p>
<dl> 
 
<dd>Set the max accessible address of your drive to any value less than the device's default native size. A power cycle is required after this command before resetting or setting a new max LBA.</dd>
</dl>
<p><b>--showConcurrentRanges</b></p>
<dl> 
 
<dd>Use this option to display the concurrent positioning ranges supported by a device. Concurrent positioning ranges are used to inform which actuator is used for a given range in LBA space.</dd>
</dl>
<p><b>--smartCheck</b></p>
<dl> 
 
<dd>Perform a SMART check on a device to see if any internal thresholds have been tripped or if the drive is still operating within specification.</dd>
</dl>
<p><b>--spinDown</b></p>
<dl> 
 
<dd>Removes power to the disk drive motor with the Standby Immediate command. Use this before moving a hard disk drive. The drive will spin back up if the operating system selects the drive. This means that an active drive will not stay spun down.</dd>
</dl>
<dl> 
<dt>WARNING: Spindown may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--writeCache</b> [info | enable | disable]</p>
<dl> 
 
<dd>Use this option to enable or disable write cache support on a drive. Use the &quot;info&quot; argument to get the current status of the write cache feature.</dd>
</dl>
<dl> 
<dt>WARNING: Changing Write Cache may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
<dd>SATA Only: ========= <b>--smartAttributes</b> [raw | hybrid | analyzed] (SATA Only)</dd> 
 
<dd>The drive will display its list of supported SMART attributes. Some attributes names are commonly standard and most others are vendor unique. In either case, the attribute thresholds are always vendor unique. Most attributes are informational and not used to determine a warranty return. Use the <b>--smartCheck</b> command to determine if one of the warranty attributes has been tripped. Seagate Support does not help to analyze SMART attributes. Output modes:</dd> 
 
<dd>raw - All hex output for those that need every single bit. hybrid - classic table view with some interpretation of some</dd></dl>
<dl> 
<dt>fields. Partial raw interpretation, but not all drive</dt> 
<dd>and firmware combinations are supported.</dd> 
<dt>analyzed - a full breakdown of all parts of each individual</dt> 
<dd>attribute's data. Full raw data interpretation only available on select devices.</dd>
<dd>NOTE: Migration to device statistics is recommended.</dd> 
 
<dd>SAS Only: ========= <b>--readyLED</b> [info | on | off | default] (SAS Only)</dd> 
 
<dd>Use this option to get the current state or change the behavior of the ready LED. See the SPL spec for full details on how this changes LED</dd></dl>
<dl> 
<dt>info - gets the current state of the ready LED.</dt> 
<dd>on - sets the ready LED to usually off unless</dd> 
<dt>processing a command.</dt> 
<dd>off - sets the ready LED to usually on unless</dd> 
<dt>processing a command</dt> 
<dd>default - sets the ready LED to the drive's default value</dd> 
<dt>WARNING: The EPC settings may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--sasPhy</b> [phy number] (SAS Only)</p>
<dl> 
 
<dd>Use this option to specify a specific phy to use with another option that uses a phy identifier value. Some tool options will assume all SAS Phys when this option is not present. Others will produce an error when a specific phy is needed for an operation. Use the <b>-i</b> option to learn more about the supported phys.</dd>
</dl>
<p>Data Destructive Commands =========================</p>
<dl> 
<dt><b>--overwrite</b> [starting LBA]</dt> 
<dd>(Clear)</dd>
<dd>Use this option to start an overwrite erase at the specified starting LBA. Combine this option with overwriteRange or time options (hours, minutes seconds) to erase a portion of the drive.</dd></dl>
<dl> 
<dt><b>--overwriteRange</b> [range in # of LBAs]</dt> 
<dd>(Clear)</dd>
<dd>Use with the overwrite option (<b>--overwrite</b>) to erase a range of LBAs on the selected drive.</dd></dl>
<p><b>--provision</b> newMaxLBA</p>
<dl> 
 
<dd>Provision your drive to a new max LBA to any value less than the device's current max LBA. A power cycle is required after this command before resetting the max LBA or changing the provisioning again. This command erases all data between the new maxLBA specified and the current maxLBA of the device. using a TRIM/UNMAP command.</dd>
</dl>
<p><b>--trim</b> or <b>--unmap</b> [starting LBA]</p>
<dl> 
 
<dd>Use one of these options to start a trim or unmap operation on a drive at the provided LBA. A range must also be provided with the range option.</dd>
</dl>
<p><b>--trimRange</b> or <b>--unmapRange</b> [range in # of LBAs]</p>
<dl> 
 
<dd>Use one of these options to specify a range to trim or unmap on a drive. A starting point must be specified with the <b>--trim</b>/--unmapRange option.</dd> 
 
<dd>openSeaChest_Basics - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Basics Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144113 User: current user</dd>
</dl>
<p>========================================================================================== Version Info for openSeaChest_Basics:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_Basics</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_Basics</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_Basics</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
