---
title: "xsetdevicemode(3)"
name: "xsetdevicemode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetdevicemode/"
description: "XSetDeviceMode – change the mode of a device"
---

<p>XSetDeviceMode – change the mode of a device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput.h&gt;
XSetDeviceMode( Display *display,
                XDevice *device,
                int mode);
display
       Specifies the connection to the X server.
device
       Specifies the device whose mode is to be changed.
mode
       Specifies the mode. You can pass Absolute, or Relative.</code></pre><h2>DESCRIPTION</h2> <pre>The XSetDeviceMode request changes the mode of an input device
that is capable of reporting either absolute positional
information or relative motion information. Not all input
devices are capable of reporting motion data, and not all are
capable of changing modes from Absolute to Relative.</pre>  <pre>XSetDeviceMode can generate a BadDevice or BadMode error.</pre> <h2>DIAGNOSTICS</h2> <pre>BadDevice
       An invalid device was specified. The specified device
       does not exist or has not been opened by this client via
       XOpenInputDevice. This error may also occur if some
       other client has caused the specified device to become
       the X keyboard or X pointer device via the
       XChangeKeyboardDevice or XChangePointerDevice requests.</pre>  <pre>BadMatch
       This error may occur if an XSetDeviceMode request is
       made specifying a device that has no valuators and
       reports no axes of motion.</pre>  <pre>BadMode
       An invalid mode was specified. This error will also be
       returned if the specified device is not capable of
       supporting the XSetDeviceMode request.</pre>
