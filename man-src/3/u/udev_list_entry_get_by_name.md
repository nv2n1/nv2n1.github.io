---
title: "udev_list_entry_get_by_name(3)"
name: "udev_list_entry_get_by_name"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_list_entry_get_by_name/"
description: "udev_list_entry, udev_list_entry_get_next, udev_list_entry_get_by_name, udev_list_entry_get_name, udev_list_entry_get_value – Iterate and access udev lists"
---

<p>udev_list_entry, udev_list_entry_get_next, udev_list_entry_get_by_name, udev_list_entry_get_name, udev_list_entry_get_value – Iterate and access udev lists</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
struct udev_list_entry *udev_list_entry_get_next(struct udev_list_entry *list_entry);
struct udev_list_entry *udev_list_entry_get_by_name(struct udev_list_entry *list_entry, const char *name);
const char *udev_list_entry_get_name(struct udev_list_entry *list_entry);
const char *udev_list_entry_get_value(struct udev_list_entry *list_entry);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_list_entry_get_next()</b> and <b>udev_list_entry_get_by_name()</b> return a pointer to the requested list entry. If no such entry can be found, or on failure, <b>NULL</b> is returned.</p>
<p>On success, <b>udev_list_entry_get_name()</b> and <b>udev_list_entry_get_value()</b> return a pointer to a constant string representing the requested value. The string is bound to the lifetime of the list entry itself. On failure, <b>NULL</b> is returned.</p> <h2>HISTORY</h2>
<p><b>udev_list_entry_get_next()</b>, <b>udev_list_entry_get_by_name()</b>, <b>udev_list_entry_get_name()</b>, and <b>udev_list_entry_get_value()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
