---
title: "ocs_fc(4)"
name: "ocs_fc"
section: "4"
letter: "o"
url: "/docs/linux/man/4-ocs_fc/"
description: "ocs_fc – Device driver for Emulex Fibre Channel Host Adapters"
---

<p><code>ocs_fc</code> – Device driver for Emulex Fibre Channel Host Adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add this line to the kernel configuration file:</p><p>device ocs_fc</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ocs_fc_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ocs_fc</code> driver provides access to Fibre Channel SCSI devices.</p>
<p>The <code>ocs_fc</code> driver supports initiator and target modes. Support is available for Arbitrated loops, Point-to-Point, and Fabric connections. FC-Tape is highly recommended for connections to tape drives that support it. FC-Tape includes four elements from the T-10 FCP-4 specification:</p>
<ul> <li>Precise Delivery of Commands</li> <li>Confirmed Completion of FCP I/O Operations</li> <li>Retransmission of Unsuccessfully Transmitted IUs</li> <li>Task Retry Identification</li>
</ul>
<p>Together these features allow for link level error recovery with tape devices. Without link level error recovery, an initiator cannot, for instance, tell whether a tape write command that has timed out resulted in all, part, or none of the data going to the tape drive. FC-Tape is automatically enabled when both the controller and target support it.</p>
 <h2>HARDWARE</h2>
<p>The <code>ocs_fc</code> driver supports these Fibre Channel adapters:</p> <dl> 
<dt>Emulex 16/8G FC GEN 5 HBAS</dt> 
<dd> <pre>LPe15004 FC Host Bus Adapters
LPe160XX FC Host Bus Adapters</pre> </dd> 
<dt>Emulex 32/16G FC GEN 6 HBAS</dt> 
<dd> <pre>LPe3100X FC Host Bus Adapters
LPe3200X FC Host Bus Adapters</pre> </dd>
</dl> <h2>UPDATING FIRMWARE</h2>
<p>Adapter firmware updates are persistent.</p>
<p>Firmware can be updated by following these steps:</p>
<ol> <li>Copy this code to a Makefile: <pre>KMOD=ocsflash
FIRMWS=imagename.grp:ocsflash
.include &lt;bsd.kmod.mk&gt;</pre> </li> <li>Replace imagename with the name of the GRP file.</li> <li>Copy the Makefile and GRP file to a local directory</li> <li>Execute <code>make</code> and copy the generated ocsflash.ko file to /lib/modules</li> <li><code>sysctl dev.ocs_fc.&lt;N&gt;.fw_upgrade=ocsflash</code></li> <li>Check kernel messages regarding status of the operation</li> <li>Reboot the machine</li>
</ol> <h2>BOOT OPTIONS</h2>
<p>Options are controlled by setting values in /boot/device.hints.</p>
<p>They are:</p>
<dl> 
<dt><var>hint.ocs_fc.N.initiator</var></dt> 
<dd>Enable initiator functionality. Default 1 (enabled), 0 to disable.</dd> 
<dt><var>hint.ocs_fc.N.target</var></dt> 
<dd>Enable target functionality. Default 1 (enabled), 0 to disable.</dd> 
<dt><var>hint.ocs_fc.N.topology</var></dt> 
<dd>Topology: 0 for Auto, 1 for NPort only, 2 for Loop only.</dd> 
<dt><var>hint.ocs_fc.N.speed</var></dt> 
<dd>Link speed in megabits per second. Possible values include: 0 Auto-speed negotiation (default), 4000 (4GFC), 8000 (8GFC), 16000 (16GFC).</dd>
</dl> <h2>SYSCTL OPTIONS</h2>
<dl> 
<dt><var>dev.ocs_fc.N.port_state</var></dt> 
<dd>Port state (read/write). Valid values are <code>online</code> and <code>offline</code>.</dd> 
<dt><var>dev.ocs_fc.N.wwpn</var></dt> 
<dd>World Wide Port Name (read/write).</dd> 
<dt><var>dev.ocs_fc.N.wwnn</var></dt> 
<dd>World Wide Node Name (read/write).</dd> 
<dt><var>dev.ocs_fc.N.fwrev</var></dt> 
<dd>Firmware revision (read-only).</dd> 
<dt><var>dev.ocs_fc.N.sn</var></dt> 
<dd>Adapter serial number (read-only).</dd> 
<dt><var>dev.ocs_fc.N.configured_speed</var></dt> 
<dd>Configured Port Speed (read/write). Valid values are: 0 Auto-speed negotiation (default), 4000 (4GFC), 8000 (8GFC), 16000 (16GFC).</dd> 
<dt><var>dev.ocs_fc.N.configured_topology</var></dt> 
<dd>Configured Port Topology (read/write). Valid values are: 0-Auto; 1-NPort; 2-Loop.</dd> 
<dt><var>dev.ocs_fc.N.current_speed</var></dt> 
<dd>Current Port Speed (read-only).</dd> 
<dt><var>dev.ocs_fc.N.current_topology</var></dt> 
<dd>Current Port Topology (read-only).</dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Broadcom website at: http://www.broadcom.com/ or E-Mail at ocs-driver-team.pdl@broadcom.com.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>ocs_fc</code> driver was written by Broadcom.</p>
