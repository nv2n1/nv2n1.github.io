---
title: "ahd(4)"
name: "ahd"
section: "4"
letter: "a"
url: "/docs/linux/man/4-ahd/"
description: "ahd – Adaptec PCI/PCI-X Ultra320 SCSI host adapter driver"
---

<p><code>ahd</code> – Adaptec PCI/PCI-X Ultra320 SCSI host adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device ahd</p><p>To compile in debugging code: options AHD_DEBUG options AHD_DEBUG_OPTS=&lt;bitmask of options&gt; options AHD_REG_PRETTY_PRINT</p><p>To configure one or more controllers to assume the target role: options AHD_TMODE_ENABLE=&lt;bitmask of units&gt;</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ahd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver provides access to the SCSI bus(es) connected to Adaptec AIC79xx host adapter chips.</p>
<p>Driver features include support for narrow and wide busses, fast, ultra, ultra2, ultra160, and ultra320 synchronous transfers, packetized transfers, tagged queueing, 512 SCB's, and target mode.</p>
<p>The <code>AHD_DEBUG_OPTS</code> option is used to control which diagnostic messages are printed to the console when <code>AHD_DEBUG</code> is enabled. Logically OR the following bits together:</p>
<table> <tr> <td><i>Value</i></td> <td>Function</td> </tr> <tr> <td>0x0001</td> <td>Show miscellaneous information</td> </tr> <tr> <td>0x0002</td> <td>Show sense data</td> </tr> <tr> <td>0x0004</td> <td>Show Serial EEPROM contents</td> </tr> <tr> <td>0x0008</td> <td>Show bus termination settings</td> </tr> <tr> <td>0x0010</td> <td>Show host memory usage</td> </tr> <tr> <td>0x0020</td> <td>Show SCSI protocol messages</td> </tr> <tr> <td>0x0040</td> <td>Show mode pointer of the chip register window</td> </tr> <tr> <td>0x0080</td> <td>Show selection timeouts</td> </tr> <tr> <td>0x0100</td> <td>Show FIFO usage messages</td> </tr> <tr> <td>0x0200</td> <td>Show Queue Full status</td> </tr> <tr> <td>0x0400</td> <td>Show SCB queue status</td> </tr> <tr> <td>0x0800</td> <td>Show inbound packet information</td> </tr> <tr> <td>0x1000</td> <td>Show S/G list information</td> </tr> <tr> <td>0x2000</td> <td>Enable extra diagnostic code in the firmware</td> </tr>
</table>
<p>The <code>AHD_REG_PRETTY_PRINT</code> option compiles in support for human-readable bit definitions for each register that is printed by the debugging code. However, it also bloats the compiled size of the driver by approximately 215KB.</p>
<p>Individual controllers may be configured to operate in the target role through the <code>AHD_TMODE_ENABLE</code> configuration option. The value assigned to this option should be a bitmap of all units where target mode is desired. For example, a value of 0x25 would enable target mode on units 0, 2, and 5. Note that target mode is only supported for ultra160 speeds and below.</p>
<p>Per target configuration performed in the SCSI-Select menu, accessible at boot, is honored by this driver. This includes synchronous/asynchronous transfers, maximum synchronous negotiation rate, wide transfers, disconnection, and the host adapter's SCSI ID.</p> <h2>HARDWARE</h2>
<p>The <code>ahd</code> driver supports the following:</p>

<ul> <li>Adaptec AIC7901 host adapter chip</li> <li>Adaptec AIC7901A host adapter chip</li> <li>Adaptec AIC7902 host adapter chip</li> <li>Adaptec 29320 host adapter</li> <li>Adaptec 39320 host adapter</li> <li>Many motherboards with on-board SCSI support</li>
</ul> <h2>SEE ALSO</h2>
<p>ahc(4), cd(4), da(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>ahd</code> driver first appeared in FreeBSD 4.7.</p> <h2>AUTHORS</h2>
<p>The <code>ahd</code> driver, the AIC7xxx sequencer-code assembler, and the firmware running on the aic79xx chips was written by Justin T. Gibbs. This manual page is based on the ahc(4) manual page.</p> <h2>BUGS</h2>
<p>The current generation of 79xx chips do not support target mode in Ultra320 mode. Target mode in general has not been well tested in this driver.</p>
