---

title: "upower(1)"
name: "upower"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upower/"
description: "upower – UPower command line tool"
---

<p>upower – UPower command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>upower [--battery] [--dump] [--enumerate] [--monitor-detail] [--monitor] [--show-info] [--version] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><i>upower</i> is a simple command line client for the <b><a href="/docs/linux/man/7-upower/">UPower</a></b>(7) daemon.</p> <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--battery</b></p>
<p>Dump all parameters for battery devices.</p>
<p><b>-d</b>, <b>--dump</b></p>
<p>Dump all parameters for all devices.</p>
<p><b>-e</b>, <b>--enumerate</b></p>
<p>Enumerate the object paths of all devices on the system.</p>
<p><b>-m</b>, <b>--monitor</b></p>
<p>Connect to the UPower daemon and print a line every time a power source is added, removed or changed.</p>
<p><b>--monitor-detail</b></p>
<p>Like <b>--monitor</b> but prints the full details of the power source whenever an event happens.</p>
<p><b>-i</b>, <b>--show-info</b> <i>OBJECT_PATH</i></p>
<p>Show information about the given device.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print version information for the client and daemon.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the DeviceKit mailing list, see <b>http://lists.freedesktop.org/mailman/listinfo/devkit-devel</b> on how to subscribe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upowerd/">upowerd</a></b>(8), <b><a href="/docs/linux/man/7-upower/">UPower</a></b>(7),</p>
