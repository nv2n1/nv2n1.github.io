---
title: "nutdrv_atcl_usb(8)"
name: "nutdrv_atcl_usb"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nutdrv_atcl_usb/"
description: "nutdrv_atcl_usb – Driver for 'ATCL FOR UPS' equipment"
---

<p>nutdrv_atcl_usb – Driver for 'ATCL FOR UPS' equipment</p> <h2>SYNOPSIS</h2>
<p>nutdrv_atcl_usb -h</p><p>nutdrv_atcl_usb -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the nutdrv_atcl_usb driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver is for UPS hardware which identifies itself as USB idVendor 0001 and idProduct 0000, and iManufacturer ATCL FOR UPS. Known manufacturers include Kanji and Plexus.</p>
<p>The UPS interface seems to be a generic USB-to-serial chip, and for hardware manufactured by Kanji and Plexus, the microcontroller appears to emulate a traditional contact-closure interface. This translates into only three states in ups.status: <b>OL</b>, <b>OB</b> and <b>OB LB</b> (similar to <b><a href="/docs/linux/man/8-genericups/">genericups</a></b>(8)), with no other dynamic status values reported.</p>
<p>Note that these USB identifiers (including the iManufacturer string) have also been seen on devices that are supported by the fuji subdriver of <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8), and some others.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional setting:</p>
<p><b>vendor =</b> <i>name</i></p>
<p>In case your iManufacturer (Vendor) string does not exactly match ATCL FOR UPS, you may provide an alternate string here (or specify &quot;NULL&quot; if the device does not provide a vendor string but you want this driver to match).</p><p>Note that a more likely case for mismatch is that your device is handled by another driver for 0001:0000 devices, such as <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8).</p>

<p><br/>
<b>Note</b>
<br/>
This driver does not intend to support USB-matching settings common to other drivers, such as <b>vendorid</b>, <b>product</b>, <b>productid</b>, <b>serial</b>, <b>device</b> or <b>bus</b>; also the <b>vendor</b> setting supported here is not a regular expression.</p> <h2>BUGS</h2>
<p>The UPS returns the same code for &quot;load power is off&quot; as for &quot;on line power&quot;. This condition will not be observed if the NUT upsmon in primary mode runs on the box powered by the UPS, but may be an issue if the UPS is monitored by a remote (secondary) system.</p>
<p>The time between the shutdown command and removal of power seems to be fixed at 30 seconds. Ensure that the NUT shutdown script is invoked as late as possible in the shutdown procedure (in case some services take longer than others to clean up).</p>
<p>Most contact-closure UPSes will not power down the load if the line power is present. This can create a race when using secondary <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) systems. See the <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) man page for more information. The solution to this problem is to upgrade to a smart protocol UPS of some kind that allows detection and proper load cycling on command.</p> <h2>AUTHOR</h2>
<p>Charles Lepple</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>The generic serial driver:</h3>
<p><b><a href="/docs/linux/man/8-genericups/">genericups</a></b>(8)</p> <h3>The Qx driver:</h3>
<p><b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8) (fuji subdriver)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
