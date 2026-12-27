---
title: "udev_device_new_from_subsystem_sysname(3)"
name: "udev_device_new_from_subsystem_sysname"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_device_new_from_subsystem_sysname/"
description: "udev_device_new_from_syspath, udev_device_new_from_devnum, udev_device_new_from_subsystem_sysname, udev_device_new_from_device_id, udev_device_new_from_environment, udev_device_ref, udev_device_unref – Create, acquire and release a udev device object"
---

<p>udev_device_new_from_syspath, udev_device_new_from_devnum, udev_device_new_from_subsystem_sysname, udev_device_new_from_device_id, udev_device_new_from_environment, udev_device_ref, udev_device_unref – Create, acquire and release a udev device object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
struct udev_device *udev_device_new_from_syspath(struct udev *udev, const char *syspath);
struct udev_device *udev_device_new_from_devnum(struct udev *udev, char type, dev_t devnum);
struct udev_device *udev_device_new_from_subsystem_sysname(struct udev *udev, const char *subsystem, const char *sysname);
struct udev_device *udev_device_new_from_device_id(struct udev *udev, const char *id);
struct udev_device *udev_device_new_from_environment(struct udev *udev);
struct udev_device *udev_device_ref(struct udev_device *udev_device);
struct udev_device *udev_device_unref(struct udev_device *udev_device);</code></pre><h2>DESCRIPTION</h2>
<p><b>udev_device_new_from_syspath()</b>, <b>udev_device_new_from_devnum()</b>, <b>udev_device_new_from_subsystem_sysname()</b>, <b>udev_device_new_from_device_id()</b>, and <b>udev_device_new_from_environment()</b> allocate a new udev device object and returns a pointer to it. This object is opaque and must not be accessed by the caller via different means than functions provided by libudev. Initially, the reference count of the device is 1. You can acquire further references, and drop gained references via <b>udev_device_ref()</b> and <b>udev_device_unref()</b>. Once the reference count hits 0, the device object is destroyed and freed.</p>
<p><b>udev_device_new_from_syspath()</b>, <b>udev_device_new_from_devnum()</b>, <b>udev_device_new_from_subsystem_sysname()</b>, and <b>udev_device_new_from_device_id()</b> create the device object based on information found in /sys/, annotated with properties from the udev-internal device database. A syspath is any subdirectory of /sys/, with the restriction that a subdirectory of /sys/devices (or a symlink to one) represents a real device and as such must contain a uevent file. <b>udev_device_new_from_devnum()</b> takes a device type, which can be <b>b</b> for block devices or <b>c</b> for character devices, as well as a devnum (see <b><a href="/docs/linux/man/3-makedev/">makedev</a></b>(3)). <b>udev_device_new_from_subsystem_sysname()</b> looks up devices based on the provided subsystem and sysname (see <b>udev_device_get_subsystem</b>(3) and <b>udev_device_get_sysname</b>(3)) and <b>udev_device_new_from_device_id()</b> looks up devices based on the provided device ID, which is a special string in one of the following four forms:</p>
<p><b>Table 1. Device ID strings</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Example</b></td> <td><b>Explanation</b></td> </tr> <tr> <td><i>b8:2</i></td> <td>block device major:minor</td> </tr> <tr> <td><i>c128:1</i></td> <td>char device major:minor</td> </tr> <tr> <td><i>n3</i></td> <td>network device ifindex</td> </tr> <tr> <td><i>+sound:card29</i></td> <td>kernel driver core subsystem:device name</td> </tr>
</table>

<p><b>udev_device_new_from_environment()</b> <br/> creates a device from the current environment (see <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)). Each key-value pair is interpreted in the same way as if it was received in an uevent (see <b>udev_monitor_receive_device</b>(3)). The keys <b>DEVPATH</b>, <b>SUBSYSTEM</b>, <b>ACTION</b>, and <b>SEQNUM</b> are mandatory.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>udev_device_new_from_syspath()</b>, <b>udev_device_new_from_devnum()</b>, <b>udev_device_new_from_subsystem_sysname()</b>, <b>udev_device_new_from_device_id()</b> and <b>udev_device_new_from_environment()</b> return a pointer to the allocated udev device. On failure, <b>NULL</b> is returned, and <i>errno</i> is set appropriately. <b>udev_device_ref()</b> returns the argument that it was passed, unmodified. <b>udev_device_unref()</b> always returns <b>NULL</b>.</p> <h2>HISTORY</h2>
<p><b>udev_device_new_from_syspath()</b>, <b>udev_device_new_from_devnum()</b>, <b>udev_device_new_from_subsystem_sysname()</b>, <b>udev_device_new_from_device_id()</b>, <b>udev_device_new_from_environment()</b>, <b>udev_device_ref()</b>, and <b>udev_device_unref()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_get_syspath</b>(3), <b>udev_device_has_tag</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
