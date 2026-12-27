---
title: "udev_monitor_set_receive_buffer_size(3)"
name: "udev_monitor_set_receive_buffer_size"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_monitor_set_receive_buffer_size/"
description: "udev_monitor_receive_device, udev_monitor_enable_receiving, udev_monitor_set_receive_buffer_size, udev_monitor_get_fd, udev_monitor_get_udev – Query and modify device monitor"
---

<p>udev_monitor_receive_device, udev_monitor_enable_receiving, udev_monitor_set_receive_buffer_size, udev_monitor_get_fd, udev_monitor_get_udev – Query and modify device monitor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
struct udev_device *udev_monitor_receive_device(struct udev_monitor *udev_monitor);
int udev_monitor_enable_receiving(struct udev_monitor *udev_monitor);
int udev_monitor_set_receive_buffer_size(struct udev_monitor *udev_monitor, int size);
int udev_monitor_get_fd(struct udev_monitor *udev_monitor);
struct udev *udev_monitor_get_udev(struct udev_monitor *udev_monitor);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_monitor_receive_device()</b> returns a pointer to a newly referenced device that was received via the monitor. The caller is responsible to drop this reference when done. On failure, <b>NULL</b> is returned.</p>
<p>On success, <b>udev_monitor_enable_receiving()</b> and <b>udev_monitor_set_receive_buffer_size()</b> return an integer greater than, or equal to, <b>0</b>. On failure, a negative error code is returned.</p>
<p>On success, <b>udev_monitor_get_fd()</b> returns the file descriptor used by this monitor. On failure, a negative error code is returned.</p>
<p><b>udev_monitor_get_udev()</b> always returns a pointer to the udev context that this monitor is associated with.</p> <h2>HISTORY</h2>
<p><b>udev_monitor_receive_device()</b>, <b>udev_monitor_enable_receiving()</b>, <b>udev_monitor_set_receive_buffer_size()</b>, <b>udev_monitor_get_fd()</b>, and <b>udev_monitor_get_udev()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_monitor_filter_update</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
