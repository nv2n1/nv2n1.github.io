---
title: "bt(4)"
name: "bt"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bt/"
description: "bt – Buslogic/Mylex MultiMaster SCSI host adapter driver"
---

<p><code>bt</code> – Buslogic/Mylex MultiMaster SCSI host adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device isa device scbus device bt</p><p>In /boot/device.hints: hint.bt.0.at="isa" hint.bt.0.port="0x330"</p><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0.</p> <h2>DESCRIPTION</h2>
<p>This driver provides access to the SCSI bus connected to a Buslogic/Mylex MultiMaster or compatible controller:</p>
<p>MultiMaster &quot;W&quot; Series Host Adapters:</p><table> <tr> <td><i>Adapter</i></td> <td><i>Bus</i></td> <td><i>Commands</i></td> <td><i>Description</i></td> </tr> <tr> <td>BT-948</td> <td>PCI</td> <td>192</td> <td>Ultra SCSI-3</td> </tr> <tr> <td>BT-958</td> <td>PCI</td> <td>192</td> <td>Wide Ultra SCSI-3</td> </tr> <tr> <td>BT-958D</td> <td>PCI</td> <td>192</td> <td>Wide Differential Ultra SCSI-3</td> </tr>
</table>
<p>MultiMaster &quot;C&quot; Series Host Adapters:</p>
<table> <tr> <td><i>Adapter</i></td> <td><i>Bus</i></td> <td><i>Commands</i></td> <td><i>Description</i></td> </tr> <tr> <td>BT-946C</td> <td>PCI</td> <td>100</td> <td>Fast SCSI-2</td> </tr> <tr> <td>BT-956C</td> <td>PCI</td> <td>100</td> <td>Wide Fast SCSI-2</td> </tr> <tr> <td>BT-956CD</td> <td>PCI</td> <td>100</td> <td>Wide Differential Fast SCSI-2</td> </tr> <tr> <td>BT-445C</td> <td>VLB</td> <td>100</td> <td>Fast SCSI-2</td> </tr> <tr> <td>BT-545C</td> <td>ISA</td> <td>50</td> <td>Fast SCSI-2</td> </tr> <tr> <td>BT-540CF</td> <td>ISA</td> <td>50</td> <td>Fast SCSI-2</td> </tr>
</table>
<p>MultiMaster &quot;S&quot; Series Host Adapters:</p>
<table> <tr> <td><i>Adapter</i></td> <td><i>Bus</i></td> <td><i>Commands</i></td> <td><i>Description</i></td> </tr> <tr> <td>BT-445S</td> <td>VLB</td> <td>30</td> <td>Fast SCSI-2</td> </tr> <tr> <td>BT-545S</td> <td>ISA</td> <td>30</td> <td>Fast SCSI-2</td> </tr> <tr> <td>BT-542D</td> <td>ISA</td> <td>30</td> <td>Differential Fast SCSI-2</td> </tr> <tr> <td>BT-542B</td> <td>ISA</td> <td>30</td> <td>SCSI-2 (542B revision H)</td> </tr>
</table>
<p>MultiMaster &quot;A&quot; Series Host Adapters:</p>
<table> <tr> <td><i>Adapter</i></td> <td><i>Bus</i></td> <td><i>Commands</i></td> <td><i>Description</i></td> </tr> <tr> <td>BT-542B</td> <td>ISA</td> <td>30</td> <td>SCSI-2 (542B revisions A - G)</td> </tr>
</table> <p>Tagged queueing is supported on 'W' series adapters, 'C' series adapters with firmware of rev 4.42 and higher, and 'S' series adapters with firmware of rev 3.35 and higher.</p>
<p>Boards with certain firmware revisions may lock up under heavy load to certain devices, especially if tagged queueing is used. Should you encounter a problem with your adapter, contact Mylex technical support and ensure you have the latest firmware for your controller.</p> <h2>HARDWARE</h2>
<p>The <code>bt</code> driver supports the following BusLogic MultiMaster “W”, “C”, “S”, and “A” series and compatible SCSI host adapters:</p>

<ul> <li>BusLogic BT-445C</li> <li>BusLogic BT-445S</li> <li>BusLogic BT-540CF</li> <li>BusLogic BT-542B</li> <li>BusLogic BT-542B</li> <li>BusLogic BT-542D</li> <li>BusLogic BT-545C</li> <li>BusLogic BT-545S</li> <li>BusLogic/BusTek BT-640</li> <li>BusLogic BT-946C</li> <li>BusLogic BT-948</li> <li>BusLogic BT-956C</li> <li>BusLogic BT-956CD</li> <li>BusLogic BT-958</li> <li>BusLogic BT-958D</li> <li>Storage Dimensions SDC3211B / SDC3211F</li>
</ul> <h2>SEE ALSO</h2>
<p>cd(4), da(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>bt</code> driver first appeared in the 386BSD patch kit.</p> <h2>AUTHORS</h2>
<p>Julian Elischer wrote a driver for the Multimaster cards that appeared in the 386BSD patch kit. The driver was rewritten by Justin T. Gibbs to take advantage of new board features and work with the CAM SCSI framework in FreeBSD 3.0.</p>
<p>Special thanks to Leonard N. Zubkoff for writing such a complete and well documented Mylex/BusLogic MultiMaster driver for Linux. Support in this driver for the wide range of MultiMaster controllers and firmware revisions, with their otherwise undocumented quirks, would not have been possible without his efforts.</p>
