---
title: "udev_device_get_parent_with_subsystem_devtype(3)"
name: "udev_device_get_parent_with_subsystem_devtype"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_device_get_parent_with_subsystem_devtype/"
description: "udev_device_get_syspath, udev_device_get_sysname, udev_device_get_sysnum, udev_device_get_devpath, udev_device_get_devnode, udev_device_get_devnum, udev_device_get_devtype, udev_device_get_subsystem, udev_device_get_driver, udev_device_get_udev, udev_device_get_parent, udev_device_get_parent_with_subsystem_devtype, udev_device_get_is_initialized, udev_device_get_action – Query device properties"
---

<p>udev_device_get_syspath, udev_device_get_sysname, udev_device_get_sysnum, udev_device_get_devpath, udev_device_get_devnode, udev_device_get_devnum, udev_device_get_devtype, udev_device_get_subsystem, udev_device_get_driver, udev_device_get_udev, udev_device_get_parent, udev_device_get_parent_with_subsystem_devtype, udev_device_get_is_initialized, udev_device_get_action - Query device properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
const char *udev_device_get_syspath(struct udev_device *udev_device);
const char *udev_device_get_sysname(struct udev_device *udev_device);
const char *udev_device_get_sysnum(struct udev_device *udev_device);
const char *udev_device_get_devpath(struct udev_device *udev_device);
const char *udev_device_get_devnode(struct udev_device *udev_device);
dev_t udev_device_get_devnum(struct udev_device *udev_device);
const char *udev_device_get_devtype(struct udev_device *udev_device);
const char *udev_device_get_subsystem(struct udev_device *udev_device);
const char *udev_device_get_driver(struct udev_device *udev_device);
struct udev *udev_device_get_udev(struct udev_device *udev_device);
struct udev_device *udev_device_get_parent(struct udev_device *udev_device);
struct udev_device *udev_device_get_parent_with_subsystem_devtype(struct udev_device *udev_device, const char *subsystem, const char *devtype);
int udev_device_get_is_initialized(struct udev_device *udev_device);
const char *udev_device_get_action(struct udev_device *udev_device);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_device_get_syspath()</b>, <b>udev_device_get_sysname()</b>, <b>udev_device_get_sysnum()</b>, <b>udev_device_get_devpath()</b>, <b>udev_device_get_devnode()</b>, <b>udev_device_get_devtype()</b>, <b>udev_device_get_subsystem()</b>, <b>udev_device_get_driver()</b> and <b>udev_device_get_action()</b> return a pointer to a constant string that describes the requested property. The lifetime of this string is bound to the device it was requested on. On failure, each function may return <b>NULL</b>.</p>
<p>On success, <b>udev_device_get_devnum()</b> returns the device type of the passed device. On failure, a device type with minor and major number set to <b>0</b> is returned.</p>
<p><b>udev_device_get_udev()</b> always returns a valid pointer to the udev context that this device belongs to.</p>
<p>On success, <b>udev_device_get_parent()</b> and <b>udev_device_get_parent_with_subsystem_devtype()</b> return a pointer to the parent device. No additional reference to this device is acquired, but the child device owns a reference to such a parent device. On failure, <b>NULL</b> is returned.</p>
<p>On success, <b>udev_device_get_is_initialized()</b> returns either <b>1</b> or <b>0</b>, depending on whether the passed device has already been initialized by udev or not. On failure, a negative error code is returned. Note that devices for which no udev rules are defined are never reported initialized.</p> <h2>HISTORY</h2>
<p><b>udev_device_get_syspath()</b>, <b>udev_device_get_sysname()</b>, <b>udev_device_get_sysnum()</b>, <b>udev_device_get_devpath()</b>, <b>udev_device_get_devnode()</b>, <b>udev_device_get_devnum()</b>, <b>udev_device_get_devtype()</b>, <b>udev_device_get_subsystem()</b>, <b>udev_device_get_driver()</b>, <b>udev_device_get_udev()</b>, <b>udev_device_get_parent()</b>, <b>udev_device_get_parent_with_subsystem_devtype()</b>, <b>udev_device_get_is_initialized()</b>, and <b>udev_device_get_action()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_device_has_tag</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
