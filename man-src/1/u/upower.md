---

title: "upower(1)"
name: "upower"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upower/"
description: "upower – UPower command line tool"
---

<p> upower &#8211; UPower command line tool </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>upower</code> [<code>--dump</code>] [<code>--enumerate</code>] [<code>--monitor-detail</code>] [<code>--monitor</code>] [<code>--show-info</code>] [<code>--version</code>] [<code>--wakeups</code>] [<code>--help</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <i>upower</i></p>
<dd>is a simple command line client for the <code><a href="/docs/linux/man/7-upower/">UPower</a></code>(7) daemon. TODO: not fully documented.</dd>
<h2>OPTIONS</h2>
<p> <code>--monitor</code></p>
<dl>
<dd> Connect to the UPower daemon and print a line every time a power source is added, removed or changed.</dd></dl>
<p> <code>--monitor-detail</code></p>
<dl>
<dd> Like <code>--monitor</code> but prints the full details of the power source whenever an event happens.</dd></dl>
<p> <code>--help</code></p>
<dl>
<dd> Show help options.</dd></dl>
<h2>AUTHOR</h2>
<p> Written by David Zeuthen &lt;davidz [at] redhat.com&gt; with a lot of help from many others.</p>
<h2>BUGS</h2>
<p> Please send bug reports to either the distribution or the DeviceKit mailing list, see m[blue]<code><a rel="nofollow" href="http://lists.freedesktop.org/mailman/listinfo/devkit-devel">http://lists.freedesktop.org/mailman/listinfo/devkit-devel</a></code>m[] on how to subscribe.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-upowerd/">upowerd</a></code>(8), <code><a href="/docs/linux/man/7-upower/">UPower</a></code>(7), </p>
