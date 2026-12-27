---
title: "udev_monitor_new_from_netlink(3)"
name: "udev_monitor_new_from_netlink"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_monitor_new_from_netlink/"
description: "udev_monitor_new_from_netlink, udev_monitor_ref, udev_monitor_unref – Create, acquire and release a udev monitor object"
---

<p>udev_monitor_new_from_netlink, udev_monitor_ref, udev_monitor_unref – Create, acquire and release a udev monitor object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
struct udev_monitor *udev_monitor_new_from_netlink(struct udev *udev, const char *name);
struct udev_monitor *udev_monitor_ref(struct udev_monitor *udev_monitor);
struct udev_monitor *udev_monitor_unref(struct udev_monitor *udev_monitor);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_monitor_new_from_netlink()</b> returns a pointer to the allocated udev monitor. On failure, <b>NULL</b> is returned. <b>udev_monitor_ref()</b> returns the argument that it was passed, unmodified. <b>udev_monitor_unref()</b> always returns <b>NULL</b>.</p> <h2>HISTORY</h2>
<p><b>udev_monitor_new_from_netlink()</b>, <b>udev_monitor_ref()</b>, and <b>udev_monitor_unref()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_filter_update</b>(3), <b>udev_monitor_receive_device</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
