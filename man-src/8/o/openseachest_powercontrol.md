---
title: "openSeaChest_PowerControl(8)"
name: "openseachest_powercontrol"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest_powercontrol/"
description: "openSeaChest_PowerControl – manual page for openSeaChest_PowerControl =========================================================================================="
---

<p>openSeaChest_PowerControl – manual page for openSeaChest_PowerControl ==========================================================================================</p> <h2>DESCRIPTION</h2>
<p>==========================================================================================</p>
<dl> 
 
<dd>openSeaChest_PowerControl - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_PowerControl Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144116 User: current user</dd>
</dl>
<p>========================================================================================== Usage =====</p>
<dl> 
 
<dd>openSeaChest_PowerControl [-d &lt;sg_device&gt;] {arguments} {options}</dd>
</dl>
<p>Examples ========</p>
<dl> 
 
<dd>openSeaChest_PowerControl <b>--scan</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>-i</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--SATInfo</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--llInfo</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--checkPowerMode</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--showEPCSettings</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--idle_a</b> 5000 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--idle_b</b> disable openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--transitionPower</b> standby_z openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--spinDown</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--transitionPowerState</b> 1 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--showNVMPowerStates</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--idle_a</b> 5000 <b>--standby_z</b> 30000 <b>--idle_b</b> enable <b>--idle_c</b> disable openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--showPowerTelemetry</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--requestPowerMeasurement</b> 120 <b>--powerMeasurementMode</b> 12 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--EPCfeature</b> enable openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--standby</b> 15000 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--idle</b> 5000 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--showAPMLevel</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--setAPMLevel</b> 128 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--showPowerConsumption</b> openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--setPowerConsumption</b> 12 openSeaChest_PowerControl <b>-d</b> /dev/sg&lt;#&gt; <b>--setPowerConsumption</b> lowest</dd>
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
 
<dd>Run openSeaChest_PowerControl in quiet mode. This is the same as <b>-v</b> 0 or <b>--verbose</b> 0</dd>
</dl>
<p><b>-v</b> [0-4], <b>--verbose</b> [0 | 1 | 2 | 3 | 4]</p>
<dl> 
 
<dd>Show verbose information. Verbosity levels are: 0 - quiet 1 - default 2 - command descriptions 3 - command descriptions and values 4 - command descriptions, values, and data buffers Example: <b>-v</b> 3 or <b>--verbose</b> 3</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Show openSeaChest_PowerControl version and copyright information &amp; exit</dd>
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
<p><b>--checkPowerMode</b></p>
<dl> 
 
<dd>Get the current power mode of a drive. On SCSI devices, this will only work if the drive has transitioned from active state to another state.</dd>
</dl>
<p><b>--EPCfeature</b> [enable | disable]</p>
<dl> 
 
<dd>Enables or disables Extended Power Conditions (EPC) support for devices. To disable EPC use <b>--EPCfeature</b> disable. Note that the EPC Feature Set is not supported on all devices. Use <b>--deviceInfo</b> option to see if EPC is supported.</dd>
</dl>
<dl> 
<dt>WARNING: The EPC settings may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--idle_a</b> [ enable | disable | default | timerValueMilliseconds ]</p>
<dl> 
<dt>Use this setting to change the EPC Idle_A power mode settings.</dt> 
<dd>enable - enable the power state disable - disable the power state default - restore default settings for this power state timerValue - number of milliseconds to set for the timer</dd> 
<dt>used in this power state. If a timer is provided</dt> 
<dd>the state will also be enabled, if not already. EPC spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. WARNING: EPC Settings may affect all LUNs/namespaces for devices</dd> 
 
<dd>with multiple logical units or namespaces.</dd></dl>
<p><b>--idle_b</b> [ enable | disable | default | timerValueMilliseconds ]</p>
<dl> 
<dt>Use this setting to change the EPC Idle_B power mode settings.</dt> 
<dd>enable - enable the power state disable - disable the power state default - restore default settings for this power state timerValue - number of milliseconds to set for the timer</dd> 
<dt>used in this power state. If a timer is provided</dt> 
<dd>the state will also be enabled, if not already. EPC spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. WARNING: EPC Settings may affect all LUNs/namespaces for devices</dd> 
 
<dd>with multiple logical units or namespaces.</dd></dl>
<p><b>--idle_c</b> [ enable | disable | default | timerValueMilliseconds ]</p>
<dl> 
<dt>Use this setting to change the EPC Idle_C power mode settings.</dt> 
<dd>enable - enable the power state disable - disable the power state default - restore default settings for this power state timerValue - number of milliseconds to set for the timer</dd> 
<dt>used in this power state. If a timer is provided</dt> 
<dd>the state will also be enabled, if not already. EPC spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. WARNING: EPC Settings may affect all LUNs/namespaces for devices</dd> 
 
<dd>with multiple logical units or namespaces.</dd></dl>
<dl> 
<dt><b>--powerMeasurementMode</b> [all | 5 | 12]</dt> 
<dd>(Seagate Only)</dd>
<dd>Use this option along with <b>--requestPowerMeasurement</b> to specify which sources to measure power on for the requested time.</dd> 
 
<dd>all - measure all power sources 5 - measure only the 5v power 12 - measure only the 12v power</dd></dl>
<dl> 
<dt><b>--requestPowerMeasurement</b> [seconds to perform measurement]</dt> 
<dd>(Seagate Only)</dd>
<dd>This option is used to specify a time to perform a power measurement for. The minimum measurement time is 22 seconds and the maximum is 65535 seconds. If a time less than 22 seconds is provided, 22 seconds will be used by the drive. A value greater than 65535 will result in error. Use the <b>--powerMeasurementMode</b> option to specify which mode to measure.</dd></dl>
<dl> 
<dt><b>--powerBalanceFeature</b> [ info | enable | disable | limited]</dt> 
<dd>(Seagate Only)</dd>
<dd>Use this option to see the state of the Seagate Power Balance feature or to change its state. Seagate's PowerBalance feature will adjust drive performance during random operations to reduce power consumption of the drive.</dd> 
 
<dd>info - will dump the state of the Power Balance feature on the screen enable - use this to enable Power Balance (lowest power consumption) disable - use this to disable Power Balance (hihgest power consumption) limited - 12w limited mode. Dual actuator SATA only</dd> 
 
<dd>Note: While this feature is available on some SAS products, it is recommended that the <b>--setPowerConsumption</b> option is used instead since it allows more levels of control. This option and the <b>--setPowerConsumption</b> option are incompatible because they use the same mode page fields (1Ah-01h).</dd></dl>
<dl> 
<dt>WARNING: Seagate Power Balance may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--showEPCSettings</b></p>
<dl> 
 
<dd>Use this option to show the current EPC settings on the screen. Only drives supporting the EPC feature will show this data and only supported power conditions will be shown.</dd>
</dl>
<dl> 
<dt><b>--showPowerTelemetry</b></dt> 
<dd>(Seagate Only)</dd>
<dd>Use this option to show the power telemetry data from a Seagate drive that supports the power telemetry feature If a measurement was not previously requested, this will show free-running mode data from the last 10 minutes. If this option is provided while a measurement is still in progress, this will show all data that is currently available Use the <b>--requestPowerMeasurement</b> option to request a power measurement with a set time window.</dd></dl>
<dl> 
<dt>NOTE: Power measurements are for the full device, not individual</dt> 
<dd>logical units. All logical units will be measured for this data.</dd>
</dl>
<p><b>--spinDown</b></p>
<dl> 
 
<dd>Removes power to the disk drive motor with the Standby Immediate command. Use this before moving a hard disk drive. The drive will spin back up if the operating system selects the drive. This means that an active drive will not stay spun down.</dd>
</dl>
<dl> 
<dt>WARNING: Spindown may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--standby</b> [ enable | disable | default | timerValueMilliseconds ] (Some settings are SAS only)</p>
<dl> 
 
<dd>Use this setting to change the standby power mode settings. NOTE: This is the legacy standby timer before EPC drives.</dd>
</dl>
<dl> 
<dt>If this is used on an EPC drive, this will modify</dt> 
<dd>the standby_z power state and timer values.</dd> 
<dt>enable</dt> 
<dd>- enable the power state (SAS Only)</dd> 
<dt>disable - disable the power state</dt> 
<dd>(SAS Only)</dd> 
<dt>default - restore default settings for this power state</dt> 
<dd>(SAS Only)</dd> 
<dt>timerValue - number of milliseconds to set for the timer</dt> 
<dd>used in this power state. If a timer is provided the state will also be enabled, if not already. Spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. ATA drives can only change the standby timer, not disable it. On ATA drives, the standby timer set by this command is volatile and drive defaults are restored on next power cycle.</dd></dl>
<dl> 
<dt>WARNING: EPC Settings may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--standby_y</b> [ enable | disable | default | timerValueMilliseconds ]</p>
<dl> 
<dt>Use this setting to change the EPC Standby_Y power mode settings.</dt> 
<dd>enable - enable the power state disable - disable the power state default - restore default settings for this power state timerValue - number of milliseconds to set for the timer</dd> 
<dt>used in this power state. If a timer is provided</dt> 
<dd>the state will also be enabled, if not already. EPC spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. WARNING: EPC Settings may affect all LUNs/namespaces for devices</dd> 
 
<dd>with multiple logical units or namespaces.</dd></dl>
<p><b>--standby_z</b> [ enable | disable | default | timerValueMilliseconds ]</p>
<dl> 
<dt>Use this setting to change the EPC Standby_Z power mode settings.</dt> 
<dd>enable - enable the power state disable - disable the power state default - restore default settings for this power state timerValue - number of milliseconds to set for the timer</dd> 
<dt>used in this power state. If a timer is provided</dt> 
<dd>the state will also be enabled, if not already. EPC spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. WARNING: EPC Settings may affect all LUNs/namespaces for devices</dd> 
 
<dd>with multiple logical units or namespaces.</dd></dl>
<p><b>--transitionPower</b> [active | idle | idleUnload | standby | idle_a | idle_b | idle_c | standby_y | standby_z | sleep]</p>
<dl> 
 
<dd>Use this option to transition the drive to a specific power state. EPC and legacy power states are supported. EPC states are only available on devices supporting the EPC feature. Supported power states:</dd> 
 
<dd>active idle - idle mode (legacy mode equivalent to idle_a on EPC) idleUnload - same as above, but heads are unloaded. This may not</dd> 
 
<dd>be supported on all devices.</dd> 
 
<dd>standby - standby mode (legacy mode equivalent to standby_z on EPC) idle_a - EPC idle mode idle_b - EPC lower power idle mode idle_c - EPC lowest power idle mode standby_y - EPC low power standby mode standby_z - EPC lowest power standby mode sleep - Sleep state. WARNING: This requires a reset to wake from.</dd>
</dl>
<dl> 
<dt>Once in this state, this tool cannot wake the drive on its own.</dt> 
<dd>The OS or adapter will need to issue a reset, which may or may not happen.</dd> 
<dt>WARNING: Transitioning power modes may affect all LUNs/namespaces</dt> 
<dd>for devices with multiple logical units or namespaces.</dd>
<dd>SATA Only: ========= <b>--disableAPM</b> (SATA Only)</dd> 
 
<dd>Use this option to disable the APM feature on a device. Note: This command is optional and some device may not</dd> 
 
<dd>disabling the APM feature.</dd></dl>
<dl> 
<dt><b>--sataDAPSfeature</b> [info | enable | disable]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to enable or disable the SATA Device Automatic Partial To Slumber Transitions (DAPS) feature. Use the &quot;info&quot; option to see the current state of the DIPM feature on the device. The use of this feature requires that the DIPM feature is enabled. NOTE: Please ensure that the host adapter/controller/driver can handle this before enabling it, otherwise the drive link may go down and the device will not be able to communicate.</dd></dl>
<dl> 
<dt><b>--sataDIPMfeature</b> [info | enable | disable]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to enable or disable the SATA Device Initiated Power Management (DIPM) feature. Use the &quot;info&quot; option to see the current state of the DIPM feature on the device. NOTE: Please ensure that the host adapter/controller/driver can handle this before enabling it, otherwise the drive link may go down and the device will not be able to communicate.</dd></dl>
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
<dt><b>--setAPMLevel</b> [1 - 254]</dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to set the APM level of a device. Valid values are between 1 and 254.</dd></dl>
<dl> 
<dt>1 = Minimum power consumption with standby mode</dt> 
<dd>2-127 = Intermediate power management with standby</dd> 
<dt>mode</dt> 
<dd>128 = Minimum power consumption without standby mode 129-253 = Intermediate power management without</dd> 
<dt>standby mode</dt> 
<dd>254 = Maximum Performance.</dd> 
<dt><b>--showAPMLevel</b></dt> 
<dd>(SATA Only)</dd>
<dd>Use this option to show the current APM level of a device</dd> 
 
<dd>SAS Only: ========= <b>--idle</b> [ enable | disable | default | timerValueMilliseconds ] (SAS Only)</dd> 
 
<dd>Use this setting to change the idle power mode settings. NOTE: This is the legacy idle timer before EPC drives.</dd></dl>
<dl> 
<dt>If this is used on an EPC drive, this will modify</dt> 
<dd>the idle_a power state and timer values.</dd> 
<dt>enable</dt> 
<dd>- enable the power state</dd> 
<dt>disable - disable the power state</dt> 
<dd>default - restore default settings for this power state timerValue - number of milliseconds to set for the timer</dd> 
<dt>used in this power state. If a timer is provided</dt> 
<dd>the state will also be enabled, if not already. Spec timers are set in 100 millisecond increments. Timers will be truncated to fit 100 millisecond increments.</dd>
<dd>When using this option, the setting is non-volatile. Use this with the <b>--volatile</b> flag to make the setting volatile. This is only available on SAS/SCSI drives as ATA drives did not have a separate configurable idle timer.</dd></dl>
<dl> 
<dt>WARNING: EPC Settings may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--sasPhy</b> [phy number] (SAS Only)</p>
<dl> 
 
<dd>Use this option to specify a specific phy to use with another option that uses a phy identifier value. Some tool options will assume all SAS Phys when this option is not present. Others will produce an error when a specific phy is needed for an operation. Use the <b>-i</b> option to learn more about the supported phys.</dd>
</dl>
<p><b>--sasPhyPartial</b> [info | enable | disable] (SAS Only)</p>
<dl> 
 
<dd>Use this option to enable or disable the partial phy power condition. This is from the enhanced phy control mode page. Use the <b>--sasPhy</b> option to specify an individual phy, otherwise this will be changed on all phys. WARNING: Configuring this setting may cause the drive to be undetectable by other hardware if this power condition is not supported by a controller or expander.</dd>
</dl>
<dl> 
<dt>WARNING: Changing SAS Phy partial may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd>
</dl>
<p><b>--sasPhySlumber</b> [info | enable | disable] (SAS Only)</p>
<dl> 
 
<dd>Use this option to enable or disable the slumber phy power condition. This is from the enhanced phy control mode page. Use the <b>--sasPhy</b> option to specify an individual phy, otherwise this will be changed on all phys. WARNING: Configuring this setting may cause the drive to be undetectable by other hardware if this power condition is not supported by a controller or expander.</dd>
</dl>
<dl> 
<dt>WARNING: Changing SAS Phy slumber may affect all LUNs/namespaces for devices</dt> 
<dd>with multiple logical units or namespaces.</dd> 
<dt><b>--setPowerConsumption</b> [default | highest | intermediate | lowest | watt value]</dt> 
<dd>(SAS Only)</dd>
<dd>This option will set the power consumption rate of the device to the value input. Options: <b>-default</b> - sets the device back to default settings <b>-highest</b> - sets the active level to &quot;highest&quot; <b>-intermediate</b> - sets the active level to &quot;intermediate&quot; <b>-lowest</b> - sets the active level to &quot;lowest&quot; <b>-watt</b> value - sets the device to a nearest watt value less than or equal to the value entered. Power consumption watt values are listed with the <b>--showPowerConsumption</b> command line option.</dd></dl>
<dl> 
<dt><b>--showPowerConsumption</b></dt> 
<dd>(SAS Only)</dd>
<dd>This option will show the power consumption rates supported by the device and the current power consumption rate of the device. Use a supported watt value with the <b>--setPowerConsumption</b> option to set the power consumption to that value.</dd> 
 
<dd>NVMe Only: ========= <b>--showNVMPowerStates</b> (NVMe Only)</dd> 
 
<dd>Use this option to display a device's supported power states.</dd></dl>
<dl> 
<dt><b>--transitionPowerState</b> [new power state]</dt> 
<dd>(NVMe Only)</dd>
<dd>Use this option to transition to a specific power state. WARNING: Transitioning the drive to a non-operational power state</dd></dl>
<dl> 
<dt>may make the device stop responding. The operating system</dt> 
<dd>may or may not block this transition. It is recommended to only use this option for operational power states</dd>
<dd>HINT:</dd> 
 
<dd>Use <b>--showNVMPowerStates</b> to view the supported states</dd> 
 
<dd>openSeaChest_PowerControl - openSeaChest drive utilities - NVMe Enabled Copyright (c) 2014-2026 Seagate Technology LLC and/or its Affiliates, All Rights Reserved openSeaChest_PowerControl Version: 26.03.2 X86_64 Build Date: May 18 2026 Today: 20260605T144117 User: current user</dd></dl>
<p>========================================================================================== Version Info for openSeaChest_PowerControl:</p>
<dl> 
 
<dd>Utility Version: 26.03.2 opensea-common Version: 6.1.0 opensea-transport Version: 10.3.0 opensea-operations Version: 9.4.0 Build Date: May 18 2026 Compiled Architecture: X86_64 Detected Endianness: Little Endian Compiler Used: GCC Compiler Version: 14.2.0 Operating System Type: Linux Operating System Version: 6.6.114-1 Operating System Name: Ubuntu 24.04.4 LTS</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>openSeaChest_PowerControl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>openSeaChest_PowerControl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info openSeaChest_PowerControl</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
