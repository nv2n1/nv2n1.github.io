---
title: "nut-ipmipsu(8)"
name: "nut-ipmipsu"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nut-ipmipsu/"
description: "nut-ipmipsu – Driver for IPMI Power Supply Units (PSU)"
---

<p>nut-ipmipsu – Driver for IPMI Power Supply Units (PSU)</p> <h2>SYNOPSIS</h2>
<p>nut-ipmipsu -h</p><p>nut-ipmipsu -a PSU_NAME [OPTIONS]</p><p>Note</p><p>This driver is experimental, and still a work-in-progress. Feedback is encouraged.</p><p>Note</p><p>This man page only documents the hardware-specific features of the nut-ipmipsu driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should support a wide range of PSUs through local IPMI interface.</p>
<p>nut-ipmipsu currently uses the GNU FreeIPMI project, for IPMI implementation.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver doesn’t support any optional settings.</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can build it by installing the libfreeipmi-dev dependencies and using configure --with-ipmi=yes.</p>
<p>You also need to give proper permissions on the local IPMI device file (/dev/ipmi0 for example) to allow the NUT user to access it.</p>
<p>An <b>udev</b> rules file (nut-ipmipsu.rules) is provided and automatically installed on an <b>udev</b> enabled system. This file is generally installed in /etc/udev/rules.d/, or /lib/udev/rules.d/ on newer systems, to address the permission settings problem.</p>
<p>For more information, refer to scripts/udev/README.adoc in NUT sources.</p> <h2>INSTANT COMMANDS</h2>
<p>This driver doesn’t support any instant commands.</p> <h2>IMPLEMENTATION</h2>
<p>The port value is used to identify the PSU. For instance, to target FRU <i>0x2</i>, use the following in <b>ups.conf</b>:</p>
 <pre>[pdu]
        driver = nut-ipmipsu
        port = id2</pre> <p>This driver will report various information related to a PSU, including:</p>

<p>•manufacturer, model, serial and part numbers,</p>

<p>•nominal voltage and frequency,</p>

<p>•actual current and voltage,</p>

<p>•status of the PSU:</p>
<p>•<i>OL</i> means that the PSU is present and providing power,</p>

<p>•<i>OFF</i> means that the PSU is present but not providing power (power cable removed),</p>

<p>•<i>stale</i> (no data) means that the PSU is not present (i.e. physically removed).</p> <p>Here is an example output for a Dell r610 server:</p>
 <pre>device.mfr: DELL
device.mfr.date: 01/05/11 - 08:51:00
device.model: PWR SPLY,717W,RDNT
device.part: 0RN442A01
device.serial: CN179721130031
device.type: psu
driver.name: nut-ipmipsu
driver.parameter.pollinterval: 2
driver.parameter.port: id2
driver.version: 2.6.1-3139M
driver.version.data: IPMI PSU driver
driver.version.internal: 0.01
input.current: 0.20
input.frequency.high: 63
input.frequency.low: 47
input.voltage: 232.00
input.voltage.maximum: 264
input.voltage.minimum: 90
ups.id: 2
ups.realpower.nominal: 717
ups.status: OL
ups.voltage: 12</pre> <h2>KNOWN ISSUES</h2> <h3>Using host names for UPS NMC</h3>
<p>An UPS network management card may be assigned a fixed/static IP address or a dynamic one (e.g. by DHCP) in your network. Due to this, you may want or have to use a dynamic naming service to access the UPS. Note that this may become a problem specifically during large outages and shutdowns, when your DHCP/DNS server might already go down while the driver needs to resolve the name involved (especially during late-shutdown hooks, when a new instance of the driver program might start just to tell the UPS to power off or to power-cycle).</p>
<p>It may be wise to ensure your OS name service client can cache the UPS name sufficiently long, or to use fixed IP addressing (and an entry in /etc/hosts for good measure, so you only have one spot to eventually re-configure this).</p> <h2>AUTHOR</h2>
<p>Arnaud Quette &lt;arnaud.quette@free.fr&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•GNU FreeIPMI home page: http://www.gnu.org/software/freeipmi/</p>
