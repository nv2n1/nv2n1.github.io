---
title: "sd_device_enumerator_get_subsystem_first(3)"
name: "sd_device_enumerator_get_subsystem_first"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_device_enumerator_get_subsystem_first/"
description: "sd_device_enumerator_get_device_first, sd_device_enumerator_get_device_next, sd_device_enumerator_get_subsystem_first, sd_device_enumerator_get_subsystem_next – Enumerates devices and get the first or next device."
---

<p>sd_device_enumerator_get_device_first, sd_device_enumerator_get_device_next, sd_device_enumerator_get_subsystem_first, sd_device_enumerator_get_subsystem_next – Enumerates devices and get the first or next device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-device.h&gt;
sd_device *sd_device_enumerator_get_device_first(sd_device_enumerator *enumerator);
sd_device *sd_device_enumerator_get_device_next(sd_device_enumerator *enumerator);
sd_device *sd_device_enumerator_get_subsystem_first(sd_device_enumerator *enumerator);
sd_device *sd_device_enumerator_get_subsystem_next(sd_device_enumerator *enumerator);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_device_enumerator_get_device_first()</b> function enumerates all matching devices under /sys/bus/<i>SUBSYSTEM</i>/devices/ and /sys/class/<i>SUBSYSTEM</i>/devices/, and returns a pointer to the first <b>sd_device</b> object. If no devices are found, <b>NULL</b> is returned.</p>
<p>The <b>sd_device_enumerator_get_device_next()</b> function returns the pointer to the next <b>sd_device</b> from the <i>enumerator</i>. It should be called after <b>sd_device_enumerator_get_device_first()</b> or after a previous call to this function. If no more devices are available, <b>NULL</b> is returned.</p>
<p>The <b>sd_device_enumerator_get_subsystem_first()</b> function enumerates all matching subsystem devices in /sys/module/, /sys/bus/, and /sys/bus/<i>SUBSYSTEM</i>/drivers/ (such as /sys/bus/pci/drivers/). It returns a pointer to the first <b>sd_device</b> object. If no devices are found <b>NULL</b> is returned. Note that this does <i>not</i> enumerate devices provided by <b>sd_device_enumerator_get_device_first/next()</b>. Hence, e.g. /sys/bus/pci/, /sys/bus/pci/drivers/ahci/ and so on are enumerated, but /sys/bus/pci/devices/0000:00:00.0/ and so on are not.</p>
<p>The <b>sd_device_enumerator_get_subsystem_next()</b> function returns the next subsystem device from the enumerator. It should be called after <b>sd_device_enumerator_get_subsystem_first()</b> or after a previous call to this function. If no more subsystem devices are available, <b>NULL</b> is returned.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a pointer to an <b>sd_device</b> object. On failure or when no more devices are available, <b>NULL</b> is returned. The returned pointers are owned by the enumerator and should not be freed by the caller.</p> <h2>HISTORY</h2>
<p><b>sd_device_enumerator_get_device_first()</b>, <b>sd_device_enumerator_get_device_next()</b>, <b>sd_device_enumerator_get_subsystem_first()</b>, and <b>sd_device_enumerator_get_subsystem_next()</b> were introduced in systemd version 240.</p> <h2>SEE ALSO</h2>
<p><b>sd_device_enumerator_new</b>(3), <b>sd_device_enumerator_add_match_parent</b>(3), <b>sd_device_ref</b>(3)</p>
