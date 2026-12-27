---
title: "udev_enumerate_scan_subsystems(3)"
name: "udev_enumerate_scan_subsystems"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_enumerate_scan_subsystems/"
description: "udev_enumerate_scan_devices, udev_enumerate_scan_subsystems, udev_enumerate_get_list_entry, udev_enumerate_add_syspath, udev_enumerate_get_udev – Query or modify a udev enumerate object"
---

<p>udev_enumerate_scan_devices, udev_enumerate_scan_subsystems, udev_enumerate_get_list_entry, udev_enumerate_add_syspath, udev_enumerate_get_udev – Query or modify a udev enumerate object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
int udev_enumerate_scan_devices(struct udev_enumerate *udev_enumerate);
int udev_enumerate_scan_subsystems(struct udev_enumerate *udev_enumerate);
struct udev_list_entry *udev_enumerate_get_list_entry(struct udev_enumerate *udev_enumerate);
int udev_enumerate_add_syspath(struct udev_enumerate *udev_enumerate, const char *syspath);
struct udev *udev_enumerate_get_udev(struct udev_enumerate *udev_enumerate);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_enumerate_scan_devices()</b>, <b>udev_enumerate_scan_subsystems()</b> and <b>udev_enumerate_add_syspath()</b> return an integer greater than, or equal to, <b>0</b>.</p>
<p>On success, <b>udev_enumerate_get_list_entry()</b> returns a pointer to the first entry in the list of found devices. If the list is empty, or on failure, <b>NULL</b> is returned.</p>
<p><b>udev_enumerate_get_udev()</b> always returns a pointer to the udev context that this enumerated object is associated with.</p> <h2>HISTORY</h2>
<p><b>udev_enumerate_scan_devices()</b>, <b>udev_enumerate_scan_subsystems()</b>, <b>udev_enumerate_get_list_entry()</b>, <b>udev_enumerate_add_syspath()</b>, and <b>udev_enumerate_get_udev()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_enumerate_add_match_subsystem</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
