---
title: "openSeaChest_NVMe(8)"
name: "openseachest_nvme"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_nvme/"
description: "openSeaChest_NVMe – manual page for openSeaChest_NVMe =========================================================================================="
---

<p>openSeaChest_NVMe – manual page for openSeaChest_NVMe ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_NVMe - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_NVMe Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144116 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_NVMe [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_NVMe <b>--scan</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> Updating firmware: openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--downloadFW</b> file.bin Updating firmware with deferred download and activating: openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--downloadFW</b> file.bin <b>--downloadMode</b> deferred <b>--activateFW</b> Updating firmware and specifying a firmware slot (NVMe) openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--downloadFW</b> file.bin <b>--downloadMode</b> deferred</dd> 
 
<dd>+</dd> 
 
<dd>openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--activateFW</b> <b>--firmwareSlot</b> 2 Formatting an NVMe device: openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--showSupportedFormats</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--nvmFormat</b> current <b>--poll</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--nvmFormat</b> 4096 <b>--poll</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--nvmFormat</b> current <b>--poll</b> <b>--nvmFmtSecErase</b> user openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--nvmFormat</b> current <b>--poll</b> <b>--nvmFmtPI</b> 1 Checking and changing power states: openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--checkPowerMode</b> openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--transitionPowerState</b> 1 openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--showNVMPowerStates</b> Pulling the Telemetry log: openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> host openSeaChest_NVMe <b>-d</b> /dev/sg&lt;#&gt; <b>--getTelemetry</b> host, <b>--telemetryDataArea</b> 2 <b>--logMode</b> bin</dd>
</dl>
<p>Return codes ============</p>
<dl> 
 
<dd>Generic/Common exit codes 0 = No Error Found 1 = Error in command line options 2 = Invalid Device Handle or Missing Device Handle 3 = Operation Failure 4 = Operation not supported 5 = Operation Aborted 6 = File Path Not Found 7 = Cannot Open File 8 = File Already Exists 9 = Need Elevated Privileges 10 = Not enough resources 11 = Error Writing File 12 = Device not found when opening handle. 13 = Device not opened. Handle is busy. 14 = Insecure Directory to read or write file Anything else = unknown error</dd>
</dl>
<p>Utility Options ===============</p>
<p><b>--echoCommandLine</b></p>
<dl> 
 
<dd>Echo the command line entered into the utility on the screen.</dd>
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
<p><b>--newFW</b> [firmware revision]</p>
<dl> 
 
<dd>Use this option to skip drives matching the provided firmware revision. This option will only do an exact match. This option should be used to skip performing an update if a drive already has this firmware revision loaded.</dd>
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
 
<dd>Run openSeaChest_NVMe in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_NVMe version and copyright information &amp; exit</dd>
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
<p><b>--activateFW</b></p>
<dl> 
 
<dd>Use this option to issue the command to activate code that was sent to the drive using a deferred download command. This will immediately activate the new code on the drive. You can use this along with a <b>--downloadFW</b> &amp; <b>--downloadMode</b> to automatically issue the activate command after the download has completed.</dd>
</dl>
<dl> 
<dt>WARNING: Firmware activation may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--checkPowerMode</b></p>
<dl> 
 
<dd>Get the current power mode of a drive. On SCSI devices, this will only work if the drive has transitioned from active state to another state.</dd>
</dl>
<dl> 
<dt><b>--transitionPowerState</b> [new power state]</dt> 
<dd>(NVMe Only)</dd>
<dd>Use this option to transition to a specific power state. WARNING: Transitioning the drive to a non-operational power state</dd></dl>
<dl> 
<dt>may make the device stop responding. The operating system</dt> 
<dd>may or may not block this transition. It is recommended to only use this option for operational power states</dd>
<dd>HINT:</dd> 
 
<dd>Use <b>--showNVMPowerStates</b> to view the supported states</dd></dl>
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
<p><b>--firmwareSlot</b>/--fwBufferID slot#</p>
<dl> 
 
<dd>Use this option to specify a firmware slot (NVMe) or a buffer ID (SCSI) along with the <b>--downloadMode</b> (SCSI) or <b>--activateFW</b> (NVMe &amp; SCSI) options. If this option is not used, a value of zero will be used instead, which means the drive will automatically select the slot number.</dd>
</dl>
<p><b>--fwdlSegSize</b> [segment size in 512B blocks]</p>
<dl> 
 
<dd>Use this option to specify a segment size in 512B blocks to use for a segmented or deferred download. This option will not affect an immediate download (full buffer at once). The default segment size used is 64. Larger segment sizes may be faster, however they may also be incompatible with controllers or drivers in the system. Smaller values are more likely to be compatible, but also slower. Use this option if the default used by the tool is not working correctly for firmware updates.</dd>
</dl>
<dl> 
<dt><b>--getFeatures</b></dt> 
<dd>[ help | list | # ]</dd>
<dd>Use this option to list the NVMe features Supported Modes:</dd></dl>
<dl> 
<dt>help</dt> 
<dd>- prints the descriptions of all</dd> 
<dt>the features</dt> 
<dd>list - lists raw values of all mandatory</dd> 
<dt>features supported by device</dt> 
<dd># - feature number will print the</dd>
<dd>humanized details</dd></dl>
<dl> 
<dt><b>--getNvmeLogPage</b></dt> 
<dd>[ error | smart | fwSlots | suppCmds | selfTest | # ]</dd>
<dd>Use this option to get the NVMe log pages Supported Modes:</dd></dl>
<dl> 
<dt>error</dt> 
<dd>- lists the valid entries found in the</dd> 
<dt>Error Information Log.</dt> 
<dd>smart - lists information found in the</dd> 
<dt>SMART/Health Information Log</dt> 
<dd>fwSlots - lists currently active Firmware slot</dd> 
<dt>and Firmware Revision in each slot.</dt> 
<dd>suppCmds - lists the commands that the controller</dd> 
<dt>supports and the effects of those commands.</dt> 
<dd>selfTest - lists the status of any device</dd> 
<dt>self-test operation in progress</dt> 
<dd>and the results of the last 20 device self-test operations.</dd> 
<dt>#</dt> 
<dd>- option to get the log page using</dd>
<dd>a number</dd></dl>
<p><b>--getTelemetry</b> [host | ctrl]</p>
<dl> 
 
<dd>Use this option to get the NVMe Telemetry data for a device. Use the <b>--telemetryDataArea</b> option to control the amount of data collected.</dd>
</dl>
<dl> 
<dt>Supported Modes:</dt> 
<dd>host - get Host Telemetry ctrl - get Ctrl Telemetry</dd>
</dl>
<p><b>--telemetryDataArea</b> [1 | 2 | 3]</p>
<dl> 
 
<dd>This is a sub-command which defines the amount of data collected by the <b>--getTelemetry</b> option. Data Area 3 is assumed if this option is not used.</dd> 
 
<dd>Supported Data Area. 1 - get minimal telemetry data 2 - get telemetry data additional to data area 2 3 - get telemetry data additional to data area 3 (default data area)</dd>
</dl>
<p><b>--listSupportedLogs</b></p>
<dl> 
 
<dd>Displays a list of all supported logs by this device type.</dd>
</dl>
<p><b>--onlyFW</b> [firmware revision]</p>
<dl> 
 
<dd>Use this option to run on all drives matching the provided firmware revision. This option will only do an exact match.</dd>
</dl>
<p><b>--clearPciErr</b></p>
<dl> 
 
<dd>Use this option to clear correctable errors.</dd>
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
<p><b>--progress</b> [nvmformat]</p>
<dl> 
 
<dd>Get the progress for a test that was started quietly without the polling option (default). You must specify a test you wish to get progress from. Ex: &quot;--progress dst&quot; or &quot;--progress sanitize&quot; The progress counts up from 0% to 100%.</dd>
</dl>
<p><b>--extSmartLog</b></p>
<dl> 
 
<dd>Use this option to Extract the Extended Smart Log Attributes.</dd>
</dl>
<dl> 
<dt><b>--logMode</b></dt> 
<dd>[ raw | binary ]</dd>
<dd>Use this option with others options such as <b>--getNvmeLogPage</b> and <b>--deviceInfo</b> to show a buffer output or to create a binary file. Supported Modes:</dd></dl>
<dl> 
<dt>raw</dt> 
<dd>- prints the raw buffer on stdout</dd> 
<dt>binary - writes data to a file with device</dt> 
<dd>Serial Number &amp; time stamp</dd>
</dl>
<p><b>--tempStats</b></p>
<dl> 
 
<dd>Use this option to get the NVMe Temperature Statistics</dd>
</dl>
<p><b>--pciStats</b></p>
<dl> 
 
<dd>Use this option to get the NVMe PCIe Statistics</dd>
</dl>
<dl> 
<dt><b>--showNVMPowerStates</b></dt> 
<dd>(NVMe Only)</dd>
<dd>Use this option to display a device's supported power states.</dd></dl>
<p><b>--showSupportedFormats</b></p>
<dl> 
 
<dd>This option will show the supported formats of a device. These can be used to change the sector size or used with a format operation. On SAS, this is the supported block lengths and protection types VPD page. (SBC4 and later) On SATA, this is the sector configuration log. (ACS4 and later) If the device does not report supported sector sizes, please consult your product manual.</dd>
</dl>
<dl> 
<dt>WARNING: Customer unique firmware may have specific requirements that</dt> 
<dd>restrict sector sizes on some products. It may not be possible to format/ fast format to common sizes like 4K or 512B due to these customer requirements.</dd>
</dl>
<p>Data Destructive Commands =========================</p>
<p><b>--nvmFmtMetadataSet</b> [ xlba | separate ] (NVMe Only)</p>
<dl> 
 
<dd>Use this option to specify how metadata is transmitted to the host system. Options:</dd> 
 
<dd>xlba - metadata is transferred as part of the logical block data separate - metadata is transferred as a separate buffer</dd> 
 
<dd>Note: Not all devices support specifying this. If this option is not provided, the NVM format will reuse the current setting.</dd>
</dl>
<dl> 
<dt><b>--nvmFmtMS</b> [ # of bytes for metadata ]</dt> 
<dd>(NVMe Only)</dd>
<dd>This option is used to specify the length of metadata with a requested logical block size. The device must support the combination of logical block size and metadata size or the format will be rejected by the device.</dd></dl>
<dl> 
<dt><b>--nvmFmtNSID</b> [all | current]</dt> 
<dd>(NVMe Only)</dd>
<dd>This option changes the NSID used when issuing the NVM format command. This can be used to control formatting an entire device or a specific namespace if the device supports specifying specific namespaces for a format command. Not all devices support this behavior. This has no effect on devices that do not support targeting a specific namespace and will format the entire device If this option is not given, the format will be issued to all namespaces by default.</dd></dl>
<dl> 
<dt><b>--nvmFmtPI</b> [ 0 | 1 | 2 | 3 ]</dt> 
<dd>(NVMe Only)</dd>
<dd>Use this option to specify the protection type to format the medium with. Note: Not all devices support protection types. If this option is not provided, the NVM format will reuse the current setting.</dd></dl>
<p><b>--nvmFmtPIL</b> [ beginning | end ] (NVMe Only)</p>
<dl> 
 
<dd>Use this option to specify the location protection information in an NVM device's metadata. Note: Not all devices support specifying this. If this option is not provided, the NVM format will reuse the current setting.</dd>
</dl>
<dl> 
<dt><b>--nvmFmtSecErase</b> [none | user | crypto] (NVMe Only)</dt> 
<dd>(None | Clear | Clear, Possible Purge)</dd>
<dd>This option is used to specify the type of erase to perform during an NVM format operation. All user data will be inaccessible upon completion of an NVM format, no matter the erase requested. Options:</dd></dl>
<dl> 
<dt>none - no secure erase requested (previous data will not be accessible,</dt> 
<dd>however the media may not have been erased by the controller.)</dd>
<dd>user - requests all user data is erased by the device. (Clear) crypto - requests a cryptographic erase of all user data. Note: this mode</dd> 
 
<dd>is not supported on all devices. (Clear, Possible Purge)</dd></dl>
<dl> 
<dt><b>--nvmFormat</b> [current | format # | sector size]</dt> 
<dd>(NVMe Only)</dd>
<dd>This option is used to start an NVM format operation. Use &quot;current&quot; to perform a format operation with the Sector size currently being used. If a value between 0 and 15 is given, then that will issue the NVM format with the specified sector size/metadata size for that supported format on the drive. Values 512 and higher will be treated as a new sector size to switch to and will be matched to an appropriate lba format supported by the drive. This command will erase all data on the drive. Combine this option with--poll to poll for progress until the format is complete. A data sanitization compliant with IEEE 2883 Clear requires the <b>--nvmFmtSecErase</b> option to be provided. Without this option the controller may not erase all user data and substitute returning zeroes for performance instead.</dd> 
 
<dd>openSeaChest_NVMe - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_NVMe Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144116 User: current user</dd></dl>
<p>========================================================================================== Version Info for openSeaChest_NVMe:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_NVMe</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_NVMe</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_NVMe</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
