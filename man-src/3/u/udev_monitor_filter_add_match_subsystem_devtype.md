---
title: "udev_monitor_filter_add_match_subsystem_devtype(3)"
name: "udev_monitor_filter_add_match_subsystem_devtype"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_monitor_filter_add_match_subsystem_devtype/"
description: "udev_monitor_filter_update, udev_monitor_filter_remove, udev_monitor_filter_add_match_subsystem_devtype, udev_monitor_filter_add_match_tag – Modify filters"
---

<p>udev_monitor_filter_update, udev_monitor_filter_remove, udev_monitor_filter_add_match_subsystem_devtype, udev_monitor_filter_add_match_tag – Modify filters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
int udev_monitor_filter_update(struct udev_monitor *udev_monitor);
int udev_monitor_filter_remove(struct udev_monitor *udev_monitor);
int udev_monitor_filter_add_match_subsystem_devtype(struct udev_monitor *udev_monitor, const char *subsystem, const char *devtype);
int udev_monitor_filter_add_match_tag(struct udev_monitor *udev_monitor, const char *tag);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_monitor_filter_update()</b>, <b>udev_monitor_filter_remove()</b>, <b>udev_monitor_filter_add_match_subsystem_devtype()</b> and <b>udev_monitor_filter_add_match_tag()</b> return an integer greater than, or equal to, <b>0</b>. On failure, a negative error code is returned.</p> <h2>HISTORY</h2>
<p><b>udev_monitor_filter_update()</b>, <b>udev_monitor_filter_remove()</b>, <b>udev_monitor_filter_add_match_subsystem_devtype()</b>, and <b>udev_monitor_filter_add_match_tag()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_monitor_receive_device</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
