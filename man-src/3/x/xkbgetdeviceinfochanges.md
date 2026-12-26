---
title: "xkbgetdeviceinfochanges(3)"
name: "xkbgetdeviceinfochanges"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetdeviceinfochanges/"
description: "XkbGetDeviceInfoChanges – Query the changes that have occurred in the button actions or indicator names and indicator maps associated with an input extension device"
---

<p>XkbGetDeviceInfoChanges – Query the changes that have occurred in the button actions or indicator names and indicator maps associated with an input extension device</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetDeviceInfoChanges (Display
    *dpy, XkbDeviceInfoPtr device_info,
    XkbDeviceChangesPtr changes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>device_info</i></dt> 
<dd>structure to update with results</dd> 
<dt><i>changes</i></dt> 
<dd>contains notes of changes that have occurred</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>changes-&gt;changed</i> field indicates which attributes of the device specified in <i>changes-&gt;device</i> have changed. The parameters describing the changes are contained in the other fields of <i>changes. XkbGetDeviceInfoChanges</i> uses that information to call <i>XkbGetDeviceInfo</i> to obtain the current status of those attributes that have changed. It then updates the local description of the device in <i>device_info</i> with the new information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbgetdeviceinfo/">XkbGetDeviceInfo</a></b>(3)</p>
