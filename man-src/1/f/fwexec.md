---
title: "fwexec(1)"
name: "fwexec"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwexec/"
description: "fwexec – upload firmware image to a connected NXT device and run it from RAM"
---

<p>fwexec – upload firmware image to a connected NXT device and run it from RAM</p> <h2>SYNOPSIS</h2>
<p>fwexec [options]... file [load_address [jump_address]]</p><pre><code>fwexec (-l|-h)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fwexec</b> utility is similar to <b>fwflash</b>(1), but the firmware image is uploaded to NXT RAM and executed from there. The image must have been compiled specially to handle this.</p>
<p>The NXT must be in bootloader mode, see <b>fwflash</b>(1) for more details.</p>
<p>The <b>fwexec</b> utility is part of LibNXT.</p> <h2>OPTIONS</h2>
<p><b>-l</b></p>
<p>List detected devices and exit.</p><p><b>-y</b></p><p>Allow reset to bootloader mode without prompt (this erases the NXT memory).</p><p><b>-h</b></p><p>Show help message and exit.</p><p><b>-b</b></p><p>Select device already in bootloader mode only, ignore other NXT devices.</p><p><b>-s</b> <i>SERIAL</i></p><p>Select device with this serial (e.g. 00:16:53:01:02:03). This does not work in bootloader mode, devices in bootloader mode are always selected.</p><p><b>-n</b> <i>NAME</i></p><p>Select device with this name (e.g. NXT). This does not work in bootloader mode, devices in bootloader mode are always selected.</p> <h2>SEE ALSO</h2>
<p><b>fwflash</b>(1)</p> <h2>AUTHOR</h2>
<p>Maintained by Nicolas Schodet &lt;nico@ni.fr.eu.org&gt;.</p>
<p>Originally written by David Anderson &lt;dave@natulte.net&gt; based on first initial version by Lawrie Griffiths.</p>
