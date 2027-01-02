---
title: "openSeaChest_Reservations(8)"
name: "openseachest_reservations"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_reservations/"
description: "openSeaChest_Reservations – manual page for openSeaChest_Reservations =========================================================================================="
---

<p>openSeaChest_Reservations – manual page for openSeaChest_Reservations ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_Reservations - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Reservations Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144117 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_Reservations [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>NOTE: This utility only supports persistent reservations.</p>
<dl> 
 
<dd>SCSI 2 reservations are not supported.</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_Reservations <b>--scan</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>--showPReservationCapabilties</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>--showFullPReservationInfo</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>--showPRegistrationKeys</b> openSeaChest_Reservations <b>-d</b> /dev/sg&lt;#&gt; <b>--showPReservations</b></dd>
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
 
<dd>Run openSeaChest_Reservations in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_Reservations version and copyright information &amp; exit</dd>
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
<dt><b>--prAllTargetPorts</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option when registering a new key to specify that it applies to all target ports. NOTE: Not all devices will support this option</dd></dl>
<dl> 
<dt><b>--prClear</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to clear all reservations using a key that is specified by the <b>--prKey</b> option. The specified key must already be registered with the device.</dd></dl>
<dl> 
<dt><b>--prKey</b> [key]</dt> 
<dd>(NVMe &amp; SAS Only)</dd>
<dd>Use this option to specify the key to use for persistent reservation options. When registering a key, this provides the value expected for your use. It should continue to be used through all persistent reseve operations until unregistered or cleared.</dd></dl>
<dl> 
<dt><b>--prPersistThroughPowerLoss</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option when registering a new key to activate the persist through power loss capability. NOTE: Not all devices will support this option</dd></dl>
<dl> 
<dt><b>--prPreempt</b> [reservation key to preempt]</dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to preempt another reservation using a registration key</dd> 
 
<dd>that is specified by the <b>--prKey</b> option.</dd> 
 
<dd>The specified key must already be registered with the device. This is used to remove a reservation from another initiator and start a new one using the specified registration key. <b>--prType</b> must also be provided to specify the type of reservation that should be active once the preempt has completed. Use with the <b>--prPreemptAbort</b> option to cause the preempt to abort all outstanding commands to the previous reservation holder.</dd></dl>
<dl> 
<dt><b>--prPreemptAbort</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to cause a preempt to abort commands to the previous reservation holder. This must be used in combination with the <b>--prPreempt</b> option in order to specify the key to preempt.</dd></dl>
<dl> 
<dt><b>--prRegister</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to register a new key as specified by the <b>--prKey</b> option. Combine this with the following options as needed: <b>--prAllTargetPorts</b> <b>--prPersistThroughPowerLoss</b> <b>--prRegisterIgnore</b></dd></dl>
<dl> 
<dt><b>--prRegisterIgnore</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option when registering a new key to instruct the device to ignore any previous registration key that has already been registered from the same initiator NOTE: Not all devices will support this option</dd></dl>
<dl> 
<dt><b>--prRelease</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to release reservation using a key that is specified by the <b>--prKey</b> option. The specified key must already be registered with the device and must have an active reservation that can be released. Use the <b>--prType</b> option to specifiy the reservation type to release.</dd></dl>
<dl> 
<dt><b>--prReserve</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to acquire a reservation using a key that is specified by the <b>--prKey</b> option. The specified key must already be registered with the device. Use the <b>--prType</b> option to specifiy the reservation type to acquire.</dd></dl>
<dl> 
<dt><b>--prType</b> [wrex | ex | wrexro | exro | wrexar | exar]</dt> 
<dd>(NVMe and SAS only)</dd>
<dd>This option specifies the type of reservation to hold. This is required for acquiring, preempting, and releasing reservations. Available reservation types:</dd></dl>
<dl> 
<dt>wrex</dt> 
<dd>- write exclusive</dd> 
<dt>ex</dt> 
<dd>- exclusive access</dd> 
<dt>wrexro - write exclusive, registrants only</dt> 
<dd>exro - exclusive access, registrants only wrexar - write exclusive, all registrants exar - exclusive access, all registrants</dd> 
<dt><b>--prUnregister</b></dt> 
<dd>(NVMe &amp; SAS only)</dd>
<dd>Use this option to unregister a key that is specified by the <b>--prKey</b> option.</dd></dl>
<dl> 
<dt><b>--showFullPReservationInfo</b></dt> 
<dd>(NVMe &amp; SAS Only)</dd>
<dd>This options reads the persistent reservation full information (registrations and reservations) and prints it to the screen.</dd></dl>
<p><b>--showPRegistrationKeys</b> (NVMe &amp; SAS Only)</p>
<dl> 
 
<dd>This options reads the persistent reservation registration keys and prints it to the screen.</dd>
</dl>
<dl> 
<dt><b>--showPReservations</b></dt> 
<dd>(NVMe &amp; SAS Only)</dd>
<dd>This options reads the persistent reservation reservations and prints it to the screen.</dd></dl>
<dl> 
<dt><b>--showPReservationCapabilties</b></dt> 
<dd>(NVMe &amp; SAS Only)</dd>
<dd>This options shows the persistent reservation capabilities for a device. NOTE: Older device supporting SPC or SPC2 may not support showing capabilities, but do support persistent reservations.</dd> 
 
<dd>openSeaChest_Reservations - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_Reservations Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144117 User: current user</dd></dl>
<p>========================================================================================== Version Info for openSeaChest_Reservations:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_Reservations</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_Reservations</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_Reservations</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
