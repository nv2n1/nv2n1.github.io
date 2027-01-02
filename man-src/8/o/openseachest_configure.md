---
title: "openSeaChest_Configure(8)"
name: "openseachest_configure"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_configure/"
description: "openSeaChest_Configure – manual page for openSeaChest_Configure =========================================================================================="
---

<p>openSeaChest_Configure – manual page for openSeaChest_Configure ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_Configure - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Configure Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144113 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_Configure [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_Configure <b>--scan</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--phySpeed</b> 2 openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--phySpeed</b> 3 <b>--sasPhy</b> 1 openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--readLookAhead</b> enable openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--nvCache</b> info openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--writeCache</b> disable openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--sctWriteCache</b> default openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--sctWriteCacheReordering</b> enable openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--freeFall</b> 0 openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--lowCurrentSpinup</b> low openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--puisFeature</b> disable openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--sscFeature</b> enable openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--readyLED</b> info openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--readyLED</b> on openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--sctReadTimer</b> 5s openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--sctWriteTimer</b> 0 <b>--volatile</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--scsiLPReset</b> all <b>--scsiLPResetPage</b> 06h openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--scsiLPReset</b> cumulative <b>--scsiLPResetPage</b> 02h <b>--volatile</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--showSCSIMP</b> 0Ah openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--showSCSIMP</b> 0Ah <b>--showSCSIMPControl</b> saved openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--showSCSIMP</b> 0Ah <b>--showMPOutputMode</b> classic openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--scsiMPReset</b> 3Fh-FFh openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--scsiMPSave</b> 3Fh-FFh openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--scsiMPRestore</b> 3Fh-FFh openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--setSCSIMP</b> 08:2:2:1=0 openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--setSCSIMP</b> file=modePageToChange.txt openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--provision</b> 134217728 openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--setMaxLBA</b> 134217728 <b>--changeIdString</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--capacityModelNumberMapping</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--dcoIdentify</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--dcoRestore</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--dcoFreezeLock</b> openSeaChest_Configure <b>-d</b> /dev/sg&lt;#&gt; <b>--dcoSetMaxLBA</b> 134217728 <b>--dcoSetMaxMode</b> udma4 <b>--dcoDisableFeat</b> hpa,puis,wrv</dd>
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
 
<dd>Run openSeaChest_Configure in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_Configure version and copyright information &amp; exit</dd>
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
<p><b>--capacityModelNumberMapping</b></p>
<dl> 
 
<dd>Use this option to display the capacity model number mapping TBD</dd>
</dl>
<p><b>--changeIdString</b></p>
<dl> 
 
<dd>Use this option to change ID string according to capacity - model number mapping. Need to use together with <b>--setMaxLBA</b> or <b>--restoreMaxLBA</b></dd>
</dl>
<p><b>--configCDLSettings</b> [fileName]</p>
<dl> 
 
<dd>Use this option to change the CDL settings. Note that the CDL Feature Set is not supported on all devices. Use <b>--deviceInfo</b> option to see if CDL is supported. Provided JSON file will be used to read the new CDL settings. Use <b>--skipValidation</b> option to skip the validation on provided JSON file. If provided settings are not valid, then error will be returned.</dd>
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
<p><b>--showCDLSettings</b> [raw | json]</p>
<dl> 
 
<dd>Use this option to show the current CDL settings. Only drives supporting the CDL feature will show this data and only supported CDL settings will be shown. Output modes:</dd> 
 
<dd>raw - Show current CDL settings on screen. json - Create JSON file with current CDL settings.</dd> 
 
<dd>Time unit for time related fields in output are</dd> 
 
<dd>s - seconds ms - milliseconds us - microseconds 500 ns - 500 nanoseconds(SAS only) 10 ms - 10 milliseconds(SAS only) 500 ms - 500 milliseconds(SAS only)</dd>
</dl>
<p><b>--setTimestamp</b></p>
<dl> 
 
<dd>Use this option to set the date and time timestamp on the device to the time based on your current system clock.</dd>
</dl>
<p><b>--writeCache</b> [info | enable | disable]</p>
<dl> 
 
<dd>Use this option to enable or disable write cache support on a drive. Use the &quot;info&quot; argument to get the current status of the write cache feature.</dd>
</dl>
<dl> 
<dt>WARNING: Changing Write Cache may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
<dd>SATA Only: ======== <b>--CDLfeature</b> [enable | disable]</dd> 
 
<dd>Enables or disables Command Duration Limit (CDL) support for devices. To disable CDL use <b>--CDLfeature</b> disable. Note that the CDL Feature Set is not supported on all devices. Use <b>--deviceInfo</b> option to see if CDL is supported.</dd></dl>
<p><b>--dcoFreezeLock</b> (SATA Only)</p>
<dl> 
 
<dd>Use this option to issue the DCO freeze-lock command. Issuing this command will prevent the ability to modify available capabilities or restore default capabilities until the device has been power cycled.</dd>
</dl>
<dl> 
<dt><b>--dcoIdentify</b></dt> 
<dd>(SATA Only)</dd>
<dd>This option will list the capabilities that can be restricted with DCO. Restricted capabilities are MWDMA and UDMA transfer modes, maximum LBA, and some ATA features or commands. This will not work if the device has been DCO frozen. NOTE: Some motherboards will issue a DCO freezelock when booted.</dd></dl>
<dl> 
<dt>If DCO is frozen each time the system is rebooted, try a</dt> 
<dd>different system or add-in card to work around this.</dd> 
<dt><b>--dcoRestore</b></dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to restore device capabilities and features hidden by DCO back to factory defaults. This can only be used if DCO is not frozen and HPA has not been used to reduce the maximum LBA already. Recommend restoring the max LBA prior to this option for best results. NOTE: Some motherboards will issue a DCO freezelock when booted.</dd></dl>
<dl> 
<dt>If DCO is frozen each time the system is rebooted, try a</dt> 
<dd>different system or add-in card to work around this.</dd> 
<dt><b>--dcoSetMaxLBA</b> [new max LBA]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to set a lower max/native max LBA using the DCO feature. This should be combined with <b>--dcoSetMaxMode</b> and <b>--dcoDisableFeat</b> to make any and all DCO related changes at the same time in one command. This will not work if the device has been DCO frozen. NOTE: Some motherboards will issue a DCO freezelock when booted.</dd></dl>
<dl> 
<dt>If DCO is frozen each time the system is rebooted, try a</dt> 
<dd>different system or add-in card to work around this.</dd> 
<dt><b>--dcoSetMaxMode</b> [udma# | mwdma# | nodma]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to set a different maximum supported DMA transfer mode using the DCO feature. This should be combined with <b>--dcoSetMaxLBA</b> and <b>--dcoDisableFeat</b> to make any and all DCO related changes at the same time in one command. The following arguments are available. Supported modes are set based on the provided maximum and all modes below the given maximum:</dd> 
 
<dd>udma6 - UDMA 6 and lower, including all MWDMA modes udma5 - UDMA 5 and lower, including all MWDMA modes udma4 - UDMA 4 and lower, including all MWDMA modes udma3 - UDMA 3 and lower, including all MWDMA modes udma2 - UDMA 2 and lower, including all MWDMA modes udma1 - UDMA 1 and lower, including all MWDMA modes udma0 - UDMA 0 and lower, including all MWDMA modes mwdma2 - MWDMA 2 and lower; No UDMA support mwdma1 - MWDMA 1 and lower; No UDMA support mwdma0 - MWDMA 0 and lower; No UDMA support nodma - No MWDMA or UDMA mode support listed in identify.</dd> 
 
<dd>This will not work if the device has been DCO frozen. NOTE: Some motherboards will issue a DCO freezelock when booted.</dd></dl>
<dl> 
<dt>If DCO is frozen each time the system is rebooted, try a</dt> 
<dd>different system or add-in card to work around this.</dd>
</dl>
<p><b>--dcoDisableFeat</b> [csv,list,of,features] (SATA Only)</p>
<dl> 
 
<dd>Use this option to disable different ATA commands and features using the DCO feature. This should be combined with <b>--dcoSetMaxLBA</b> and <b>--dcoSetMaxMode</b> to make any and all DCO related changes at the same time in one command. The following arguments are available. Specifying a feature that the drive does not support restricting or does not support at all will not be considered an error. Below is a full list of features that can be given with this option. it is unlikely a drive will support restricting all of these features.</dd> 
 
<dd>wrv - Write-Read-Verify feature smtCvSt - SMART Conveyance self-test smtSelSt - SMART Seledtive self-test fua - Forced Unit Access tlc - Time Limited Commands streaming - Streaming Feature set 48b - 48bit addressing hpa - Host Protected Area (HPA) aam - Automatic Accoustic Management tcq - Tagged Command Queuing (TCQ) puis - Power Up In Standby (PUIS) sec - ATA Security smtErrLog - SMART Error Logging smtSt - SMART Self-test smart - SMART Feature set ssp - SATA Software Settings Preservation (SSP) asyncNot - SATA Asynchronous Notification ipm - SATA Interface Power Management nzBuff - SATA Non-Zero Buffer Offsets ncq - SATA Native Command Queuing (NCQ) nvc - Non-Volatile Cache (NVCache) nvcpm - NVCache Power Management wue - Write Uncorrectable Ext tcg - Trusted Computing Group ffc - Free-fall Control dsm - Data Set Management trim - TRIM (Data Set Management) epc - Extended Power Conditions</dd> 
 
<dd>This will not work if the device has been DCO frozen. NOTE: Some motherboards will issue a DCO freezelock when booted.</dd>
</dl>
<dl> 
<dt>If DCO is frozen each time the system is rebooted, try a</dt> 
<dd>different system or add-in card to work around this.</dd> 
<dt><b>--freeFall</b> [info | enable | disable | sensitivity value]</dt> 
<dd>(SATA only)</dd>
<dd>Use this option to configure the Free Fall control feature found on some SATA drives. This feature allows the drive to take action if it detects it is in free fall to protect the data from harm due to a drop.</dd></dl>
<dl> 
<dt>info - use this to see the current sensitivity value</dt> 
<dd>enable - this option will set the sensitivity to the vendor's</dd> 
<dt>recommended value.</dt> 
<dd>disable - this will disable the free fall control feature. sensitivity value - set a value between 1 and 255 to control</dd> 
<dt>how sensitive the detection is. A value of zero</dt> 
<dd>will set the vendor's recommended value.</dd> 
<dt><b>--lowCurrentSpinup</b> [ low | ultra | disable ]</dt> 
<dd>(SATA Only) (Seagate Only)</dd>
<dd>Use this option to set the state of the low current spinup feature on Seagate SATA drives. When this setting is enabled for low or ultra low mode, the drive will take longer to spinup and become ready. Note: This feature is not available on every drive. Note: Some products will support low, but not the ultra</dd> 
 
<dd>low current spinup mode.</dd></dl>
<dl> 
<dt><b>--puisFeature</b> [ info | spinup | enable | disable ]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to enable or disable the power up in standby (PUIS) feature on SATA drives. Arguments:</dd></dl>
<dl> 
<dt>info</dt> 
<dd>- display information about the PUIS support on the device</dd> 
<dt>spinup</dt> 
<dd>- issue the PUIS spinup set features command to spin up</dd> 
<dt>the device to active/idle state.</dt> 
<dd>enable - enable the PUIS feature using setfeatures command disable - disable the PUIS feature using setfeatures command</dd> 
<dt>Note: If this is configured on the drive with a jumper, this</dt> 
<dd>command will fail.</dd>
<dd>Note2: Not all products support this feature. WARNING: Before enabling this feature on any SAS/SATA HBA,</dd></dl>
<dl> 
<dt>check the HBA documentation to see if this feature</dt> 
<dd>is supported by the HBA. Enabling this on an HBA that does not support this feature will cause the drive to stop showing up to the host OS or even in the HBA's firmware/BIOS/UEFI configuration.</dd>
</dl>
<p><b>--sscFeature</b> [info | default | enable | disable] (SATA Only) (Seagate Only)</p>
<dl> 
 
<dd>Use this option to change or view the SSC (Spread Spectrum Clocking) mode on a Seagate SATA drive. Only change this setting if you are experiencing compatibility problems with the drive in a system. info - show current SSC state default - set to drive default mode enable - enable SSC disable - disable SSC</dd>
</dl>
<p><b>--sctReadTimer</b> [info | value | default] (SATA Only)</p>
<dl> 
 
<dd>Use this option to set the read command timer value for synchronous commands and NCQ commands with in-order data delivery enabled. Note: this timer starts at the time that the drive processes the command, not the time it is received. When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. Use the &quot;info&quot; argument to get the current status of the read timer. A value of 0 means that all possible error recovery will be performed before returning status. Other values should include a unit to know the time to use. If no unit is provided, it is assumed to be the value * 100 ms Ex1: <b>--sctReadTimer</b> 15s for a 15 second timer. Ex2: <b>--sctReadTimer</b> 15000ms for a 15 second timer expressed in milliseconds Ex2: <b>--sctReadTimer</b> 150 for a 15 second timer with no units specified The maximum time that can be specified is 1 hour, 49 minutes, 13 seconds Using the &quot;default&quot; argument restores default settings. Note: On some SAT HBAs/bridges, status will not be able to be determined due to HBA/bridge limitations.</dd>
</dl>
<p><b>--sctWriteCache</b> [info | enable | disable | default] (SATA Only)</p>
<dl> 
 
<dd>Use this option to enable or disable write cache support on a drive using SMART command transport. When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. When using this option, the <b>--writeCache</b> option will always return success, but no write cache changes will occur. This follows ATA spec. Using the &quot;default&quot; argument returns the drive to default settings and allowing the <b>--writeCache</b> option to work again. Use the &quot;info&quot; argument to get the current status of the write cache feature. Note: On some SAT HBAs/bridges, status will not be able to be determined due to HBA/bridge limitations.</dd>
</dl>
<p><b>--sctWriteCacheReordering</b> [info | enable | disable | default] (SATA Only)</p>
<dl> 
 
<dd>Use this option to enable or disable write cache reordering support on a drive using SMART command transport. Write cache reordering allows the drive to reorder moving data out of cache to media for better performance on synchronous commands. Asynchronous commands are only affected when in-order data delivery is enabled. When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. Use the &quot;info&quot; argument to get the current status of the write cache reordering feature. Note: On some SAT HBAs/bridges, status will not be able to be determined due to HBA/bridge limitations.</dd>
</dl>
<p><b>--sctWriteTimer</b> [info | value | default] (SATA Only)</p>
<dl> 
 
<dd>Use this option to set the write command timer value for synchronous commands and NCQ commands with in-order data delivery enabled. Note: this timer starts at the time that the drive processes the command, not the time it is received. When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. Use the &quot;info&quot; argument to get the current status of the write timer. A value of 0 means that all possible error recovery will be performed before returning status. Other values should include a unit to know the time to use. If no unit is provided, it is assumed to be the value * 100 ms Ex1: <b>--sctWriteTimer</b> 15s for a 15 second timer. Ex2: <b>--sctWriteTimer</b> 15000ms for a 15 second timer expressed in milliseconds Ex2: <b>--sctWriteTimer</b> 150 for a 15 second timer with no units specified The maximum time that can be specified is 1 hour, 49 minutes, 13 seconds Using the &quot;default&quot; argument restores default settings. Note: On some SAT HBAs/bridges, status will not be able to be determined due to HBA/bridge limitations.</dd>
</dl>
<dl> 
<dt><b>--wrv</b> [ info | all | vendor | # | disable ]</dt> 
<dd>(SATA Only)</dd>
<dd>This option can report the current configuration of the ATA Write-Read-Verify feature, enable the feature, or disable the feature. Enabling this feature instructs the device to perform a verification of all data after it has been written. Enabling this may result in lower device performance. If write caching is enabled, this feature may return completion before writing to the medium and verifying the medium. If Write caching is disabled, the write and verification must complete before returning command status. Argument usage:</dd></dl>
<dl> 
<dt>info</dt> 
<dd>- Display the current status of the feature</dd> 
<dt>all</dt> 
<dd>- set verification on for all written sectors</dd> 
<dt>vendor</dt> 
<dd>- set verification for the 1st vendor specific</dd>
<dd>number of sectors.</dd></dl>
<dl> 
<dt>#</dt> 
<dd>- Perform verification for the first user defined</dd> 
<dt>number of sectors. Note: This is rounded up to the</dt> 
<dd>nearest 1024 sectors. Max value of 261120 sectors.</dd>
<dd>disable - disable the Write-Read-Verify feature.</dd> 
 
<dd>SAS Only: ======== <b>--nvCache</b> [info | enable | disable] (SAS Only)</dd> 
 
<dd>Use this option to enable or disable the SCSI Non-Volatile cache</dd> 
 
<dd>on a drive. Use the &quot;info&quot; argument to get</dd> 
 
<dd>the current status of the Non-Volatile Cache setting.</dd></dl>
<dl> 
<dt>WARNING: Changing NV Cache may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--readyLED</b> [info | on | off | default] (SAS Only)</p>
<dl> 
 
<dd>Use this option to get the current state or change the behavior of the ready LED. See the SPL spec for full details on how this changes LED</dd>
</dl>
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
<dl> 
<dt><b>--scsiLPReset</b> [cumulative | threshold | defCumulative | defThreshold | all]</dt> 
<dd>(SAS only)</dd>
<dd>Use this option to reset all SCSI Log Pages. If the device is compliant with SPC4 or later, the <b>--scsiLPResetPage</b> option may be used to specify a specific page to reset. The <b>--volatile</b> option may also be passed to prevent saving changes.</dd></dl>
<dl> 
<dt>cumulative - reset the cumulative values</dt> 
<dd>threshold - reset the threshold values defCumulative - reset the cumulative values to default without saving. defThreshold - reset the threshold values to default without saving. all - sends the log page reset command to all of the above control values</dd> 
<dt>WARNING: Resetting log pages may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--scsiLPResetPage</b> [page# | page-subpage#]</dt> 
<dd>(SAS only)</dd>
<dd>This option is used to specify a specific page, and/or subpage to be used with the <b>--scsiLPReset</b> option. NOTE: This option will only work on newer drives compliant with the SPC4 specification.</dd></dl>
<dl> 
<dt>WARNING: Resetting log pages may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--scsiMPReset</b> [page# | page-subpage#]</dt> 
<dd>(SAS only)</dd>
<dd>This option will reset the specified mode page(s) to their default settings. Valid page numbers range from 0 to 3Fh. Valid subpage numbers range from 0 to FFh. (MP) Mode page 3Fh specifies all mode pages and can be used to reset all mode pages. (SP) Subpage FFh specifies all subpages of a given page and will reset all those subpages. Using both MP 3Fh and SP FFh will reset all pages and subpages on a device.</dd></dl>
<dl> 
<dt>WARNING: Resetting mode pages may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--scsiMPRestore</b> [page# | page-subpage#]</dt> 
<dd>(SAS only)</dd>
<dd>This option will restore the specified mode page(s) to their saved settings. Valid page numbers range from 0 to 3Fh. Valid subpage numbers range from 0 to FFh. (MP) Mode page 3Fh specifies all mode pages and can be used to restore all mode pages. (SP) Subpage FFH specifies all subpages of a given page and will restore all those subpages. Using both MP 3Fh and SP FFh will restore all pages and subpages on a device.</dd></dl>
<dl> 
<dt>WARNING: Restoring mode pages may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--scsiMPSave</b> [page# | page-subpage#]</dt> 
<dd>(SAS only)</dd>
<dd>This option will save the current specified mode page(s) to the saved settings. Valid page numbers range from 0 to 3Fh. Valid subpage numbers range from 0 to FFh. (MP) Mode page 3Fh specifies all mode pages and can be used to save all mode pages. (SP) Subpage FFH specifies all subpages of a given page and will save all those subpages. Using both MP 3Fh and SP FFh will save all pages and subpages on a device.</dd></dl>
<dl> 
<dt>WARNING: Saving mode pages may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--setSCSIMP</b> [ mp[-sp]:byte:highestBit:fieldWidthInBits=value | file=filename.txt ]</dt> 
<dd>(SAS only)</dd>
<dd>Use this option to set a specific field in a mode page to a value. There are two argument formats to this option: 1. The first format expects a mode page (in hex), optionally a subpage code (in hex),</dd> 
 
<dd>the byte offset that the field starts at (in decimal), the highest bit the field starts at (0-7), the width of the field in as a number of bits (decimal), and the value to set (hex or decimal) A maximum of 64bits can be set at a time with this option.</dd> 
 
<dd>2. The second format is a text file that contains all bytes of the mode page in hex. Each byte</dd> 
 
<dd>must be separated by a space, new line, or underscore. It is recommended that this file is created by copy-pasting the output of the <b>--showSCSIMP</b> option's default classic view, then modifying after that. Example use of the arguments:</dd> 
 
<dd>1. Setting WCE to zero on caching MP from a file:</dd> 
 
<dd>command line: file=cachingModePage.txt File contents: 88 12 10 00 FF FF 00 00 FF FF FF FF 90 20 00 00 00 00 00 00</dd> 
 
<dd>2. Setting WCE to zero on caching MP from command line:</dd> 
 
<dd>command line: 08:2:2:1=0</dd> 
 
<dd>3. Setting DLC to one on Control Extension MP from command line:</dd> 
 
<dd>command line: 0A-01:4:3:1=1</dd></dl>
<dl> 
<dt>WARNING: Changing mode pages may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--showMPOutputMode</b> [classic | buffer]</dt> 
<dd>(SAS Only)</dd>
<dd>Use this option to control the format of the output when displaying a SCSI mode page. Modes:</dd></dl>
<dl> 
<dt>classic - This output is a classic output from old SCSI manuals where the bytes of</dt> 
<dd>the page are output in a rows across the screen in hexadecimal format.</dd> 
<dt>buffer</dt> 
<dd>- This output is a formatted buffer showing offsets on the top and side in hex.</dd> 
<dt>This will output each row with up to 16 bytes of data before moving to the</dt> 
<dd>next row.</dd> 
<dt><b>--showSCSIMP</b> [page# | page-subpage#]</dt> 
<dd>(SAS only)</dd>
<dd>This option will display the specified mode page on the screen as raw hexadecimal data bytes. Use <b>--showSCSIMPControl</b> to control the output. If <b>--showSCSIMPControl</b> is not provided, the current values will be shown.</dd></dl>
<dl> 
<dt><b>--showSCSIMPControl</b> [current | default | saved | changeable | all]</dt> 
<dd>(SAS only)</dd> 
<dt>Use this option to control the output of the <b>--showSCSIMP</b> option.</dt> 
<dd>current - show the current values of the mode page. default - show the default values of the mode page. saved - show the saved values of the mode page. changeable - show the changable fields in a mode page. all - show all of the above formats for a given mode page.</dd>
</dl>
<p>Data Destructive Commands =========================</p>
<p><b>--provision</b> newMaxLBA</p>
<dl> 
 
<dd>Provision your drive to a new max LBA to any value less than the device's current max LBA. A power cycle is required after this command before resetting the max LBA or changing the provisioning again. This command erases all data between the new maxLBA specified and the current maxLBA of the device. using a TRIM/UNMAP command.</dd> 
 
<dd>openSeaChest_Configure - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Configure Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144114 User: current user</dd>
</dl>
<p>========================================================================================== Version Info for openSeaChest_Configure:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_Configure</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_Configure</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_Configure</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
