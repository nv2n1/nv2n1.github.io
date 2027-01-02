---
title: "astribank_allow(8)"
name: "astribank_allow"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astribank_allow/"
description: "astribank_allow – License Xorcom Astribank (xpp) capabilities."
---

<p>astribank_allow – License Xorcom Astribank (xpp) capabilities.</p> <h2>SYNOPSIS</h2>
<p>astribank_allow -D device-path [ options ]</p><p>astribank_allow [-h]</p><h2>DESCRIPTION</h2>
<p>Modern Astribanks (with USB product id's 116x) contain capabilities that may be licensed.</p>
<p><b>astribank_allow</b> is used to upload/download the licensing information to/from the device.</p>
<p>Uploading a valid license file to an Astribank, changes its capabilities. The change becomes effective after a firmware reset (either by powering the device off and on again, or via the <b>astribank_tool</b> full reset option).</p>
<p>Downloading license from the device, produces a valid license file for its current capabilities. This may be backed up, so the device may be later restored to its previous capabilities.</p>
<p>The license file contains both a human readable description of the device capabilities for the end user and a hash of the licensing information used by Xorcom to generate/modify licensed capabilities.</p>
 <h2>OPTIONS</h2>
<p><b>-D</b> <i>device-path</i></p>
<p>Required. The device to read from/write to. This is <i>bus_num</i>/<i>device_num</i>, where <i>bus_num</i> and <i>device_num</i> are the first two numbers in the output of <a href="/docs/linux/man/8-lsusb/">lsusb</a>(8) or <a href="/docs/linux/man/8-dahdi_hardware/">dahdi_hardware</a>(8). On older versions of this tool you needed a complete path to the device, which would be /dev/bus/usb/<i>bus_num</i>/<i>device_num</i>, or /proc/bus/usb/<i>bus_num</i>/<i>device_num</i>.</p>
<p><b>-w</b></p>
<p>Write capabilities to EEPROM, otherwise read capabilities</p>
<p><b>-f <i>filename</i></b></p>
<p>License filename (stdin/stdout if not specified)</p>
<p><b>-m <i>num</i></b></p>
<p>Choose the numeric code of license markers to generate. This code select the type of <i>BEGIN</i>.../<i>END</i>... strings that delimit the license body.</p><p>Valid marker codes are listed with the <b>-h</b> option. The default (and first) code is <b>1</b>. Zero is illegal value.</p> <p><b>-v</b></p>
<p>Increase verbosity. May be used multiple times.</p>
<p><b>-d <i>mask</i></b></p>
<p>Set debug mask to <i>mask</i>. Default is 0, 0xFF is &quot;everything&quot;.</p>
<p><b>-h</b></p>
<p>Displays usage message.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fxload/">fxload</a>(8), <a href="/docs/linux/man/8-lsusb/">lsusb</a>(8), astribank_hexload(8), astribank_tool(8)</p>
 <h2>AUTHOR</h2>
<p>Alex Landau</p>
