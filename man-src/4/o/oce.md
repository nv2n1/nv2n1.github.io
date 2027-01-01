---
title: "oce(4)"
name: "oce"
section: "4"
letter: "o"
url: "/docs/linux/man/4-oce/"
description: "oce – Device driver for Emulex OneConnect 10Gb network adapters"
---

<p><code>oce</code> – Device driver for Emulex OneConnect 10Gb network adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device oce</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_oce_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>Emulex OneConnect adapters come in various skews and with different combinations of NIC, FCoE and iSCSI functions. The <code>oce</code> driver claims the NIC functions in all these adapters.</p>
<p>The <code>oce</code> driver supports VLAN Hardware offload, TCP checksum offload, TCP segmentation offload (TSO), Large receive offload (LRO), Bonding, Jumbo frames (from 1500 - 9000), Multiple TX queues, Receive-Side Scaling (RSS) and MSI-X interrupts.</p> <h2>HARDWARE</h2>
<p>The <code>oce</code> driver supports the following network adapters:</p>

<ul> <li>Emulex BladeEngine 2</li> <li>Emulex BladeEngine 3</li> <li>Emulex Lancer</li>
</ul> <h2>UPDATING FIRMWARE</h2>
<p>Adapter firmware updates are persistent.</p>
<p>Firmware can be updated by following the steps below:</p>
<ol> <li>Copy the below code to a Makefile: <pre>KMOD=elxflash
FIRMWS=imagename.ufi:elxflash
.include &lt;bsd.kmod.mk&gt;</pre> </li> <li>Replace imagename in above with UFI file name</li> <li>Copy Makefile and UFI file to a directory</li> <li>Execute make &amp; copy generated elxflash.ko to /lib/modules</li> <li>sysctl dev.oce.&lt;if_id&gt;.fw_upgrade=elxflash</li> <li>Reboot the machine</li>
</ol>
<p>In case of issues with supplied UFI, flashing fails with one of the following errors.</p>

<ol> <li>&quot;Invalid BE3 firmware image&quot;</li> <li>&quot;Invalid Cookie. Firmware image corrupted ?&quot;</li> <li>&quot;cmd to write to flash rom failed.&quot;</li>
</ol> <h2>SUPPORT</h2>
<p>For general information and support, go to the Emulex website at: http://www.Emulex.com/ or E-Mail at freebsd-drivers@emulex.com.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>oce</code> driver was written by freebsd-drivers@emulex.com.</p>
