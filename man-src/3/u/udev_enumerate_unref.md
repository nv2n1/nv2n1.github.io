---
title: "udev_enumerate_unref(3)"
name: "udev_enumerate_unref"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_enumerate_unref/"
description: "udev_enumerate_new, udev_enumerate_ref, udev_enumerate_unref – Create, acquire and release a udev enumerate object"
---

<p>udev_enumerate_new, udev_enumerate_ref, udev_enumerate_unref – Create, acquire and release a udev enumerate object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
struct udev_enumerate *udev_enumerate_new(struct udev *udev);
struct udev_enumerate *udev_enumerate_ref(struct udev_enumerate *udev_enumerate);
struct udev_enumerate *udev_enumerate_unref(struct udev_enumerate *udev_enumerate);</code></pre><h2>DESCRIPTION</h2>
<p><b>udev_enumerate_new()</b> creates an enumeration context to scan /sys/.</p>
<p><b>udev_enumerate_ref()</b> takes a reference of an enumeration context.</p>
<p><b>udev_enumerate_unref()</b> drops a reference of an enumeration context. If the refcount reaches zero, all resources of the enumeration context will be released.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>udev_enumerate_new()</b> returns a pointer to the allocated enumeration object. On failure, <b>NULL</b> is returned. <b>udev_enumerate_ref()</b> returns the argument that it was passed, unmodified. <b>udev_enumerate_unref()</b> always returns <b>NULL</b>.</p> <h2>HISTORY</h2>
<p><b>udev_enumerate_new()</b>, <b>udev_enumerate_ref()</b>, and <b>udev_enumerate_unref()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_add_match_subsystem</b>(3), <b>udev_enumerate_scan_devices</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
