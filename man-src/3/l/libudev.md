---
title: "libudev(3)"
name: "libudev"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libudev/"
description: "libudev – API for enumerating and introspecting local devices"
---

<p>libudev – API for enumerating and introspecting local devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;</code></pre><p>pkg-config --cflags --libs libudev</p><h2>DESCRIPTION</h2>
<p>libudev.h provides an API to introspect and enumerate devices on the local system. This library is supported, but should not be used in new projects. Please see <b>sd-device</b>(3) for an equivalent replacement with a more modern API.</p>
<p>All functions require a libudev context to operate. This context can be created via <b>udev_new</b>(3). It is used to track library state and link objects together. No global state is used by libudev, everything is always linked to a udev context.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p>
<p>To introspect a local device on a system, a udev device object can be created via <b>udev_device_new_from_syspath</b>(3) and friends. The device object allows one to query current state, read and write attributes and lookup properties of the device in question.</p>
<p>To enumerate local devices on the system, an enumeration object can be created via <b>udev_enumerate_new</b>(3).</p>
<p>To monitor the local system for hotplugged or unplugged devices, a monitor can be created via <b>udev_monitor_new_from_netlink</b>(3).</p>
<p>Whenever libudev returns a list of objects, the <b>udev_list_entry</b>(3) API should be used to iterate, access and modify those lists.</p>
<p>Furthermore, libudev also exports legacy APIs that should not be used by new software (and as such are not documented as part of this manual). This includes the hardware database known as <b>udev_hwdb</b> (please use the new <b>sd-hwdb</b>(3) API instead) and the <b>udev_queue</b> object to query the udev daemon (which should not be used by new software at all).</p> <h2>SEE ALSO</h2>
<p><b>udev_new</b>(3), <b>udev_device_new_from_syspath</b>(3), <b>udev_enumerate_new</b>(3), <b>udev_monitor_new_from_netlink</b>(3), <b>udev_list_entry</b>(3), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-device</b>(3), <b>sd-hwdb</b>(3), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1)</p>
