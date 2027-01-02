---
title: "fwflash(1)"
name: "fwflash"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwflash/"
description: "fwflash – flash firmware image to a connected NXT device"
---

<p>fwflash – flash firmware image to a connected NXT device</p> <h2>SYNOPSIS</h2>
<p>fwflash [options]... file</p><pre><code>fwflash (-l|-h)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fwflash</b> utility takes a firmware image file and sends it to a connected NXT device through USB. It takes only one parameter which is the firmware file to send. This file usually has the .bin or .rfw extension and a size of 262144 octets.</p>
<p>Connect the NXT using a USB cable. Make sure it is detected by the computer when powered on.</p>
<p>If you run <b>fwflash</b> now, it should report that the NXT is found, but not running in bootloader mode. <b>fwflash</b> can reset the NXT to bootloader for you.</p>
<p><b>The next step will erase the current firmware image!</b></p>
<p>If you answer &quot;RESET&quot;, <b>fwflash</b> will erase the current firmware and will wait for the NXT to be detected in bootloader mode. The prompt can be skipped using the <b>-y</b> option.</p>
<p>Another option is to reset the NXT manually. To do so, press and hold, for at least five seconds, the reset button which is hidden in the pin hole under the USB port. The brick should make a clicking noise and be detected by the computer in SAM-BA mode.</p>
<p>You can then use <b>fwflash</b> to send the firmware. After a few seconds, it should announce successful flashing.</p>
<p>In case of problem, check your USB cable, and your device permissions.</p>
<p>The <b>fwflash</b> utility is part of LibNXT.</p> <h2>OPTIONS</h2>
<p><b>-l</b></p>
<p>List detected devices and exit.</p><p><b>-y</b></p><p>Allow reset to bootloader mode without prompt (this erases the NXT memory).</p><p><b>-h</b></p><p>Show help message and exit.</p><p><b>-b</b></p><p>Select device already in bootloader mode only, ignore other NXT devices.</p><p><b>-s</b> <i>SERIAL</i></p><p>Select device with this serial (e.g. 00:16:53:01:02:03). This does not work in bootloader mode, devices in bootloader mode are always selected.</p><p><b>-n</b> <i>NAME</i></p><p>Select device with this name (e.g. NXT). This does not work in bootloader mode, devices in bootloader mode are always selected.</p> <h2>SEE ALSO</h2>
<p><b>fwexec</b>(1)</p> <h2>AUTHOR</h2>
<p>Maintained by Nicolas Schodet &lt;nico@ni.fr.eu.org&gt;.</p>
<p>Originally written by David Anderson &lt;dave@natulte.net&gt;.</p>
