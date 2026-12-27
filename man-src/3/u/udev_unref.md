---
title: "udev_unref(3)"
name: "udev_unref"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udev_unref/"
description: "udev_new, udev_ref, udev_unref – Create, acquire and release a udev context object"
---

<p>udev_new, udev_ref, udev_unref – Create, acquire and release a udev context object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libudev.h&gt;
struct udev *udev_new(void);
struct udev *udev_ref(struct udev *udev);
struct udev *udev_unref(struct udev *udev);</code></pre><h2>DESCRIPTION</h2>
<p><b>udev_new()</b> allocates a new udev context object and returns a pointer to it. This object is opaque and must not be accessed by the caller via different means than functions provided by libudev. Initially, the reference count of the context is 1. You can acquire further references, and drop gained references via <b>udev_ref()</b> and <b>udev_unref()</b>. Once the reference count hits 0, the context object is destroyed and freed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>udev_new()</b> returns a pointer to the allocated udev context. On failure, <b>NULL</b> is returned. <b>udev_ref()</b> returns the argument that it was passed, unmodified. <b>udev_unref()</b> always returns <b>NULL</b>.</p> <h2>HISTORY</h2>
<p><b>udev_new()</b>, <b>udev_ref()</b>, and <b>udev_unref()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-udevd-service/">systemd-udevd.service</a></b>(8)</p>
