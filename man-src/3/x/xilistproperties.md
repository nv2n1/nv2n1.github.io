---
title: "xilistproperties(3)"
name: "xilistproperties"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xilistproperties/"
description: "XIListProperties – List a device's properties."
---

<p>XIListProperties – List a device's properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput2.h&gt;
Atom* XListProperties( Display *display,
                       int deviceid,
                       int *nprops_return);
display
       Specifies the connection to the X server.
deviceid
       The device to list the properties for.
nprops_return
       Specifies the number of Atoms returned.</code></pre><h2>DESCRIPTION</h2>
<p>The XIListProperties function returns a list of the properties associated with the input device specified with deviceid. Each device may have an arbitrary number of properties attached, some of which were created by the driver and/or server, others created by clients at runtime.</p>
<p>The client is expected to free the list of properties using XFree.</p>
<p>XIListProperties can generate a BadDevice error.</p> <h2>DIAGNOSTICS</h2>
<p>BadDevice An invalid device was specified. The device does not exist.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xichangeproperty/">XIChangeProperty</a>(3), <a href="/docs/linux/man/3-xigetproperty/">XIGetProperty</a>(3), <a href="/docs/linux/man/3-xideleteproperty/">XIDeleteProperty</a>(3)</p>
