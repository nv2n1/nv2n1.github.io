---
title: "openSeaChest_SMART(8)"
name: "openseachest_smart"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_smart/"
description: "openSeaChest_SMART – manual page for openSeaChest_SMART =========================================================================================="
---

<p>openSeaChest_SMART – manual page for openSeaChest_SMART ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_SMART - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_SMART Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144117 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_SMART [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_SMART <b>--scan</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--smartCheck</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--shortDST</b> <b>--captive</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--conveyanceDST</b> <b>--poll</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--longDST</b> <b>--poll</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--idd</b> short openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--idd</b> long <b>--captive</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--abortDST</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--showDSTLog</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--smartAttributes</b> hybrid openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--showNvmeHealth</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--deviceStatistics</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--smartFeature</b> enable openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--setMRIE</b> 6 openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--smartInfo</b> openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--smartAttributeAutosave</b> disable openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--smartAutoOffline</b> enable openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--showSMARTErrorLog</b> comprehensive openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--showSMARTErrorLog</b> summary <b>--smartErrorLogFormat</b> raw openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--showSCSIDefects</b> g <b>--defectFormat</b> bfi openSeaChest_SMART <b>-d</b> /dev/sg&lt;#&gt; <b>--dstAndClean</b> <b>--errorLimit</b> 40</dd>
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
 
<dd>Run openSeaChest_SMART in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_SMART version and copyright information &amp; exit</dd>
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
<p><b>--progress</b> [dst, idd]</p>
<dl> 
 
<dd>Get the progress for a test that was started quietly without the polling option (default). You must specify a test you wish to get progress from. Ex: &quot;--progress dst&quot; or &quot;--progress sanitize&quot; The progress counts up from 0% to 100%.</dd>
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
<p><b>--abortDST</b></p>
<dl> 
 
<dd>Abort a diagnostic Drive Self Test that is in progress.</dd>
</dl>
<p><b>--abortIDD</b> (Seagate Only)</p>
<dl> 
 
<dd>Abort a Seagate In Drive Diagnostic (IDD) that is in progress. This may return failure if IDD is not running or has already completed running.</dd>
</dl>
<p><b>--captive</b> or <b>--foreground</b></p>
<dl> 
 
<dd>Use this option to run a DST operation in captive/foreground mode. This mode may allow a device to test more of itself and may be slightly faster than offline/background mode since it does not need to service additional command during the test. When using this mode, the utility must wait the entire time for the DST to complete and progress cannot be indicated during this time.</dd>
</dl>
<p><b>--conveyanceDST</b></p>
<dl> 
 
<dd>Execute a conveyance diagnostic drive self test. A conveyance test can be used to check if a drive has incurred handling damage. This test can take up to 2 minutes to complete. Use the <b>--poll</b> argument to make this operation poll for progress until complete. Use the <b>--progress</b> dst command to check on the completion percentage (%) and test result. NOTE: conveyance DST may take longer if there is other disk usage while the DST is running. If the DST takes longer than 10 minutes it will automatically be aborted while polling for progress. To override this behavior, use the <b>--noTimeLimit</b> option.</dd>
</dl>
<p><b>--deviceStatistics</b></p>
<dl> 
 
<dd>Use this option to display the device statistics reported by the device. On SATA, this uses the Device Statistics log, and the notifications log (if DSN feature is supported) to display these statistics. On SAS, various log pages are read to collect a bunch of reported parameter information.</dd>
</dl>
<p><b>--errorLimit</b> [limit in number of LBAs]</p>
<dl> 
 
<dd>Use this option to specify a different error limit for a user generic or long generic read test or DST and Clean. This must be a number of</dd> 
 
<dd>logical LBAs to have errors. If a drive has multiple logical sectors per physical sector, this number will</dd> 
 
<dd>be adjusted for you to reflect the drive architecture.</dd>
</dl>
<dl> 
<dt><b>--idd</b> [short | long]</dt> 
<dd>(Seagate Only)</dd>
<dd>Start an In Drive Diagnostic (IDD) test on a Seagate drive. Not all tests are supported by all products. If a selected test is not supported, the utility will return a error code meaning &quot;not supported&quot;. Short: Reset and Recalibration test. Be careful running this</dd> 
 
<dd>test on the boot device.</dd></dl>
<dl> 
<dt>Long:</dt> 
<dd>Reset and Recalibration test and test G list and P list</dd> 
<dt>Note: the <b>--captive</b> option can be added to run the long test in</dt> 
<dd>foreground/captive mode. This allows for G-list healing and some additional checks to be performed. This may not work on some products.</dd> 
<dt>Note: Progress cannot be checked for the first 2 minutes of IDD.</dt> 
<dd>The drive is busy with the test and is not able to respond. Attempting to retrieve progress during this time will hang and may cause the IDD to abort due to the host issuing resets to recover access to the drive.</dd>
</dl>
<p><b>--longDST</b></p>
<dl> 
 
<dd>Execute a long diagnostic drive self test. This test takes hours to complete. A 2TB drive may take six (6) hours to complete. Use with the <b>--poll</b> argument to let SeaChest check for progress and print it to the screen until complete. Use the <b>--progress</b> dst command to check on the completion percentage(%) and test result. This test stops on the first error. Use <b>--abortDST</b> to manually stop the test. SAS drives give status in 1% increments. SATA drives give status in 10% increments which means more than an hour may elapse between updates on a SATA drive &gt; 2TB.</dd> 
 
<dd>If the <b>--longDST</b> poll option is running and you want to abort the test then you will need to open a second terminal window and run the <b>--abortDST</b> command. Otherwise, it is safe to restart the system while long DST is running which also ends the test. NOTE: Long DST may take longer if there is other disk usage while the DST is running. If the DST takes longer than 5x the drive reported time, it will automatically be aborted while polling for progress. To override this behavior, use the--noTimeLimit option.</dd>
</dl>
<p><b>--shortDST</b></p>
<dl> 
 
<dd>Execute a short diagnostic drive self test. This test can take up to 2 minutes to complete. Use the <b>--poll</b> argument to make this operation poll for progress until complete. Use the <b>--progress</b> dst command to check on the completion percentage (%) and test result. NOTE: Short DST may take longer if there is other disk usage while the DST is running. If the DST takes longer than 10 minutes it will automatically be aborted while polling for progress. To override this behavior, use the <b>--noTimeLimit</b> option.</dd>
</dl>
<p><b>--showDSTLog</b></p>
<dl> 
 
<dd>This option will show the entries in the DST log. Up to 21 entries may be shown (pending drive support) and will be shown with the most recent entry first.</dd>
</dl>
<p><b>--showFARM</b></p>
<dl> 
 
<dd>Use this option to show the data in the FARM log. FARM is the Field Accessible Reliability Metrics that can be reported from a Seagate hard drive. Farm data has a few sections available:</dd>
</dl>
<dl> 
<dt>General Drive Info</dt> 
<dd>Workload Statistics Error Statistics Environment Statistics Reliability Statistics</dd>
<dd>Newer Seagate HDDs may be able to report more information than older models. Data that can be reported may vary depending on the capabilities of a given product.</dd></dl>
<p><b>--smartCheck</b></p>
<dl> 
 
<dd>Perform a SMART check on a device to see if any internal thresholds have been tripped or if the drive is still operating within specification.</dd>
</dl>
<dl> 
<dt><b>--smartFeature</b> [ enable | disable ]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to enable or disable the SMART feature on a SATA drive. Note: This command is declared obsolete in ACS4.</dd> 
 
<dd>SATA Only: ========= <b>--smartAttributes</b> [raw | hybrid | analyzed] (SATA Only)</dd> 
 
<dd>The drive will display its list of supported SMART attributes. Some attributes names are commonly standard and most others are vendor unique. In either case, the attribute thresholds are always vendor unique. Most attributes are informational and not used to determine a warranty return. Use the <b>--smartCheck</b> command to determine if one of the warranty attributes has been tripped. Seagate Support does not help to analyze SMART attributes. Output modes:</dd> 
 
<dd>raw - All hex output for those that need every single bit. hybrid - classic table view with some interpretation of some</dd></dl>
<dl> 
<dt>fields. Partial raw interpretation, but not all drive</dt> 
<dd>and firmware combinations are supported.</dd> 
<dt>analyzed - a full breakdown of all parts of each individual</dt> 
<dd>attribute's data. Full raw data interpretation only available on select devices.</dd>
<dd>NOTE: Migration to device statistics is recommended.</dd></dl>
<dl> 
<dt><b>--smartAttributeAutosave</b> [ enable | disable ]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to enable or disable SMART attribute auto-save on an ATA drive. Note: This command is declared obsolete in ACS4.</dd></dl>
<dl> 
<dt><b>--smartAutoOffline</b> [ enable | disable ]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to enable or disable SMART auto-off-line feature on an ATA drive.</dd></dl>
<dl> 
<dt><b>--shortDST</b></dt> 
<dd>(SATA Only)</dd>
<dd>Execute the SMART off-line data collection routine on an ATA drive. This will run for the amount of time the device specifies that this operation will take to complete. Progress updates are not available while this is running. Some drives allow other commands to be processed and some require no interruption while this routine completes. This routine does vendor unique activities to update the SMART data and SMART attributes the device reports. If the SMART auto-off-line feature is supported and enabled, then this routine is already running automatically in the background periodically.</dd></dl>
<p><b>--showSMARTErrorLog</b> [ summary | comprehensive ] (SATA Only)</p>
<dl> 
 
<dd>This option will display the ATA SMART Error log on the screen. Use &quot;summary&quot; to view the summary SMART error log (last 5 entries) Use &quot;comprehensive&quot; to view all the entires the drive has available. Specifying &quot;comprehensive&quot; will automatically pull the ext error log on drives that support 48bit LBAs. Note: The summary error log will truncate 48bit commands, so some information</dd> 
 
<dd>will be missing to describe the operation of certain commands.</dd>
</dl>
<dl> 
<dt><b>--smartErrorLogFormat</b> [ raw | detailed ]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to change the format of the output from the <b>--showSMARTErrorLog</b> option. The default mode is &quot;detailed&quot;</dd></dl>
<p><b>--smartInfo</b> (SATA Only)</p>
<dl> 
 
<dd>This option will show SMART information reported by a given device.</dd> 
 
<dd>SAS Only: ========= <b>--defectFormat</b> [ # | shortBlock | longBlock | xbfi | xchs | bfi | chs ] (SAS Only)</dd> 
 
<dd>This option set the format of the defects to output. Not all drives will support all defect modes! SSDs will only support block modes! Arguments: (name | #)</dd> 
 
<dd>shortBlock | 0 - show the defects in short block address mode (drives &lt; 32bit LBA) xbfi | 1 - show the defects in extended bytes from index mode xchs | 2 - show the defects in extended physical cylinder-head-sector mode longBlock | 3 - show the defects in long block address mode (drives &gt; 32bit LBA) bfi | 4 - show the defects in bytes from index mode chs | 5 - show the defects in physical cylinder-head-sector mode</dd>
</dl>
<dl> 
<dt><b>--setMRIE</b> [ default | 0 - 6 ]</dt> 
<dd>(SAS Only)</dd>
<dd>Use this option to change the MRIE mode on the informational exceptions mode page.</dd></dl>
<dl> 
<dt>default - set to the drive default</dt> 
<dd>0 - disable exception reporting 1 - Asynchronous reporting (obsolete) 2 - Establish unit attention condition 3 - Conditionally generate recovered error 4 - Unconditionally generate recovered error 5 - Generate no sense 6 - Report on request</dd> 
<dt>WARNING: Changing MRIE may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--showSCSIDefects</b> [ p | g | pg ]</dt> 
<dd>(SAS Only)</dd>
<dd>This option will display the SCSI defects on the screen. The arguments to this will tell whether to get the grown, primary, or primary and grown defects from the drive. Use the <b>--defectFormat</b> option to specify the mode to display the defects. If no mode is specified, physical cylinder-head-sector mode is assumed Arguments:</dd> 
 
<dd>p - use this option to pull and display the primary (factory) defects g - use this option to pull and display the grown (reallocated) defects</dd> 
 
<dd>The above options can be combined to pull and display both defect lists.</dd> 
 
<dd>NVMe Only: ========= <b>--showNvmeHealth</b> (NVMe Only)</dd> 
 
<dd>The drive will display the NVMe Health log (also called SMART log). All standardized fields will be printed to the screen for the device.</dd></dl>
<p>Data Destructive Commands =========================</p>
<p><b>--dstAndClean</b></p>
<dl> 
 
<dd>Runs DST, then checks for an error and repairs the error if possible. This continues until all errors reported by DST are fixed, or when the error limit is reached. The default limit is 50 errors.</dd> 
 
<dd>openSeaChest_SMART - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_SMART Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144117 User: current user</dd>
</dl>
<p>========================================================================================== Version Info for openSeaChest_SMART:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_SMART</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_SMART</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_SMART</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
