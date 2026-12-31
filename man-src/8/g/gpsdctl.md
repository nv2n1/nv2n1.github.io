---
title: "gpsdctl(8)"
name: "gpsdctl"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gpsdctl/"
description: "gpsdctl – tool for sending commands to gpsd over its control socket"
---

<p>gpsdctl – tool for sending commands to gpsd over its control socket</p> <h2>SYNOPSIS</h2>
<pre><code>gpsdctl action device</code></pre><h2>OPTIONS</h2>
<p><b>action</b></p>
<p>may be <i>add</i> or <i>remove</i>. If no daemon instance is running when an <i>add</i> is requested, this program will launch one.</p>
<p><b>device</b></p>
<p>argument should be the pathname of a device. The device will be opened by <b>gpsd</b> to read sensor data.</p> <h2>DESCRIPTION</h2>
<p>This is a tool for sending an instance of <b>gpsd</b> commands over its control socket to add or remove devices from the daemon’s device list. It is not intended to be called by users, but rather by the Linux hotplug system and similar facilities.</p> <h2>ENVIRONMENT</h2>
<p>Two environment variables are interpreted.</p>
<p><b>GPSD_SOCKET</b></p>
<p>sets the location of the control socket. If the effective user ID of this program is root then it usually defaults to <i>/run/gpsd.sock</i>, although some systems may use the deprecated <i>/var/run/gpsd.sock</i> instead. Non-root users will use <i>/tmp/gpsd.sock</i>.</p>
<p><b>GPSD_OPTIONS</b></p>
<p>may be a list of options to be passed to gpsd when this tool launches it. It defaults to an empty string.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>if the action was unknown or the write to the control socket failed,</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3), <b><a href="/docs/linux/man/3-libgpsmm/">libgpsmm</a></b>(3), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1).</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
