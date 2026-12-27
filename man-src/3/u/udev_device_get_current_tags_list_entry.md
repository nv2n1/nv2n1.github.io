---
title: "udev_device_get_current_tags_list_entry(3)"
name: "udev_device_get_current_tags_list_entry"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_device_get_current_tags_list_entry/"
description: "udev_device_has_tag, udev_device_has_current_tag, udev_device_get_devlinks_list_entry, udev_device_get_properties_list_entry, udev_device_get_tags_list_entry, udev_device_get_current_tags_list_entry, udev_device_get_sysattr_list_entry, udev_device_get_property_value, udev_device_get_sysattr_value, udev_device_set_sysattr_value – Retrieve or set device attributes"
---

<p>udev_device_has_tag, udev_device_has_current_tag, udev_device_get_devlinks_list_entry, udev_device_get_properties_list_entry, udev_device_get_tags_list_entry, udev_device_get_current_tags_list_entry, udev_device_get_sysattr_list_entry, udev_device_get_property_value, udev_device_get_sysattr_value, udev_device_set_sysattr_value - Retrieve or set device attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
int udev_device_has_tag(struct udev_device *udev_device, const char *tag);
int udev_device_has_current_tag(struct udev_device *udev_device, const char *tag);
struct udev_list_entry *udev_device_get_devlinks_list_entry(struct udev_device *udev_device);
struct udev_list_entry *udev_device_get_properties_list_entry(struct udev_device *udev_device);
struct udev_list_entry *udev_device_get_tags_list_entry(struct udev_device *udev_device);
struct udev_list_entry *udev_device_get_current_tags_list_entry(struct udev_device *udev_device);
struct udev_list_entry *udev_device_get_sysattr_list_entry(struct udev_device *udev_device);
const char *udev_device_get_property_value(struct udev_device *udev_device, const char *key);
const char *udev_device_get_sysattr_value(struct udev_device *udev_device, const char *sysattr);
int udev_device_set_sysattr_value(struct udev_device *udev_device, const char *sysattr, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p><b>udev_device_has_tag()</b> returns a value larger than zero if the specified device object has the indicated tag assigned to it, and zero otherwise. See <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) for details on the tags concept. <b>udev_device_has_current_tag()</b> executes a similar check, however only determines whether the indicated tag was set as result of the most recent event seen for the device. Tags are &quot;sticky&quot;, i.e. once set for a device they remain on the device until the device is unplugged, even if the rules run for later events of the same device do not set them anymore. Any tag for which <b>udev_device_has_current_tag()</b> returns true will hence also return true when passed to <b>udev_device_has_tag()</b>, but the opposite might not be true, in case a tag is no longer configured by the rules applied to the most recent device even.</p>
<p><b>udev_device_get_tags_list_entry()</b> returns a udev_list_entry object, encapsulating a list of tags set for the specified device. Similar, <b>udev_device_get_current_tags_list_entry()</b> returns a list of tags set for the specified device as effect of the most recent device event seen (see above for details on the difference).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>udev_device_has_tag()</b> and <b>udev_device_has_current_tag()</b> return positive or <b>0</b>, depending on whether the device has the given tag or not. On failure, a negative error code is returned.</p>
<p>On success, <b>udev_device_get_devlinks_list_entry()</b>, <b>udev_device_get_properties_list_entry()</b>, <b>udev_device_get_tags_list_entry()</b>, <b>udev_device_get_current_tags_list_entry()</b> and <b>udev_device_get_sysattr_list_entry()</b> return a pointer to the first entry of the retrieved list. If that list is empty, or if an error occurred, <b>NULL</b> is returned.</p>
<p>On success, <b>udev_device_get_property_value()</b> and <b>udev_device_get_sysattr_value()</b> return a pointer to a constant string of the requested value. On error, <b>NULL</b> is returned. Attributes that may contain <b>NUL</b> bytes should not be retrieved with <b>udev_device_get_sysattr_value()</b>; instead, read them directly from the files within the device's syspath.</p>
<p>On success, <b>udev_device_set_sysattr_value()</b> returns an integer greater than, or equal to, <b>0</b>. On failure, a negative error code is returned. Values that contain <b>NUL</b> bytes should not be set with this function; instead, write them directly to the files within the device's syspath.</p> <h2>HISTORY</h2>
<p><b>udev_device_get_devlinks_list_entry()</b>, <b>udev_device_get_properties_list_entry()</b>, <b>udev_device_get_tags_list_entry()</b>, <b>udev_device_get_sysattr_list_entry()</b>, <b>udev_device_get_property_value()</b>, <b>udev_device_has_tag()</b>, <b>udev_device_get_sysattr_value()</b>, and <b>udev_device_set_sysattr_value()</b> were added in version 221.</p>
<p><b>udev_device_has_current_tag()</b> and <b>udev_device_get_current_tags_list_entry()</b> were added in version 247.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_device_get_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
