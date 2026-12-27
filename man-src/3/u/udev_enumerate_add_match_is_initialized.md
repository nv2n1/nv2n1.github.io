---
title: "udev_enumerate_add_match_is_initialized(3)"
name: "udev_enumerate_add_match_is_initialized"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_enumerate_add_match_is_initialized/"
description: "udev_enumerate_add_match_subsystem, udev_enumerate_add_nomatch_subsystem, udev_enumerate_add_match_sysattr, udev_enumerate_add_nomatch_sysattr, udev_enumerate_add_match_property, udev_enumerate_add_match_sysname, udev_enumerate_add_match_tag, udev_enumerate_add_match_parent, udev_enumerate_add_match_is_initialized – Modify filters"
---

<p>udev_enumerate_add_match_subsystem, udev_enumerate_add_nomatch_subsystem, udev_enumerate_add_match_sysattr, udev_enumerate_add_nomatch_sysattr, udev_enumerate_add_match_property, udev_enumerate_add_match_sysname, udev_enumerate_add_match_tag, udev_enumerate_add_match_parent, udev_enumerate_add_match_is_initialized - Modify filters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
int udev_enumerate_add_match_subsystem(struct udev_enumerate *udev_enumerate, const char *subsystem);
int udev_enumerate_add_nomatch_subsystem(struct udev_enumerate *udev_enumerate, const char *subsystem);
int udev_enumerate_add_match_sysattr(struct udev_enumerate *udev_enumerate, const char *sysattr, const char *value);
int udev_enumerate_add_nomatch_sysattr(struct udev_enumerate *udev_enumerate, const char *sysattr, const char *value);
int udev_enumerate_add_match_property(struct udev_enumerate *udev_enumerate, const char *property, const char *value);
int udev_enumerate_add_match_sysname(struct udev_enumerate *udev_enumerate, const char *sysname);
int udev_enumerate_add_match_tag(struct udev_enumerate *udev_enumerate, const char *tag);
int udev_enumerate_add_match_parent(struct udev_enumerate *udev_enumerate, struct udev_device *parent);
int udev_enumerate_add_match_is_initialized(struct udev_enumerate *udev_enumerate);</code></pre><h2>RETURN VALUE</h2>
<p>On success, <b>udev_enumerate_add_match_subsystem()</b>, <b>udev_enumerate_add_nomatch_subsystem()</b>, <b>udev_enumerate_add_match_sysattr()</b>, <b>udev_enumerate_add_nomatch_sysattr()</b>, <b>udev_enumerate_add_match_property()</b>, <b>udev_enumerate_add_match_sysname()</b>, <b>udev_enumerate_add_match_tag()</b>, <b>udev_enumerate_add_match_parent()</b> and <b>udev_enumerate_add_match_is_initialized()</b> return an integer greater than, or equal to, <b>0</b>.</p> <h2>HISTORY</h2>
<p><b>udev_enumerate_add_match_subsystem()</b>, <b>udev_enumerate_add_nomatch_subsystem()</b>, <b>udev_enumerate_add_match_sysattr()</b>, <b>udev_enumerate_add_nomatch_sysattr()</b>, <b>udev_enumerate_add_match_property()</b>, <b>udev_enumerate_add_match_sysname()</b>, <b>udev_enumerate_add_match_tag()</b>, <b>udev_enumerate_add_match_parent()</b>, and <b>udev_enumerate_add_match_is_initialized()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_enumerate_scan_devices</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
