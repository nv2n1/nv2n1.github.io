---

title: "devkit-power(1)"
name: "devkit-power"
section: "1"
letter: "d"
url: "/docs/linux/man/1-devkit-power/"
description: "devkit-power – DeviceKit-power command line tool"
---

<p> devkit-power &#8211; DeviceKit-power command line tool </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>devkit-power</code> [<code>--enumerate</code>] [<code>--monitor</code>] [<code>--monitor-detail</code>] [<code>--help</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <i>devkit-power</i></p>
<dd>is a simple command line client for the <code><a href="/docs/linux/man/7-devicekit-power/">DeviceKit-power</a></code>(7) daemon. TODO: not fully documented.</dd>
<h2>OPTIONS</h2>
<p> <code>--monitor</code></p>
<dl>
<dd> Connect to the DeviceKit-power daemon and print a line every time a power source is added, removed or changed.</dd></dl>
<p> <code>--monitor-detail</code></p>
<dl>
<dd> Like <code>--monitor</code> but prints the full details of the power source whenever an event happens.</dd></dl>
<p> <code>--help</code></p>
<dl>
<dd> Show help options.</dd></dl>
<h2>AUTHOR</h2>
<p> Written by David Zeuthen davidz [at] redhat.com with a lot of help from many others.</p>
<h2>BUGS</h2>
<p> Please send bug reports to either the distribution or the DeviceKit mailing list, see m[blue]<code><a rel="nofollow" href="http://lists.freedesktop.org/mailman/listinfo/devkit-devel">http://lists.freedesktop.org/mailman/listinfo/devkit-devel</a></code>m[] on how to subscribe.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-devkit-power-daemon/">devkit-power-daemon</a></code>(8), <code><a href="/docs/linux/man/7-devicekit-power/">DeviceKit-power</a></code>(7), </p>
