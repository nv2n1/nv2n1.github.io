---
title: "xlistdeviceproperties(3)"
name: "xlistdeviceproperties"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xlistdeviceproperties/"
description: "XListDeviceProperties – List a device's properties."
---

<p>XListDeviceProperties – List a device's properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput.h&gt;
Atom* XListDeviceProperties( Display *display,
                             XDevice *device,
                             int *nprops_return);
display
       Specifies the connection to the X server.
device
       The device to list the properties for.
nprops_return
       Specifies the number of Atoms returned.</code></pre><h2>DESCRIPTION</h2> <pre>The XListDeviceProperties function returns a list of the
properties associated with the input device specified in
device. Each device may have an arbitrary number of properties
attached, some of which were created by the driver and/or
server, others created by clients at runtime.</pre>  <pre>The client is expected to free the list of properties using
XFree.</pre>  <pre>XListDeviceProperties can generate a BadDevice error.</pre> <h2>DIAGNOSTICS</h2> <pre>BadDevice
       An invalid device was specified. The device does not
       exist.</pre> <h2>SEE ALSO</h2> <pre>XChangeDeviceProperty(3),
XGetDeviceProperty(3),
XDeleteDeviceProperty(3)</pre>
