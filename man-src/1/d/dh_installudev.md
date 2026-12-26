---

title: "dh_installudev(1)"
name: "dh_installudev"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installudev/"
description: "dh_installudev – install udev rules files"
---

<p>dh_installudev – install udev rules files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installudev [debhelper options] [-n] [--name=name] [--priority=priority]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installudev</b> is a debhelper program that is responsible for installing <b>udev</b> rules files.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.udev</dt> 
<dd>Installed into <i>usr/lib/udev/rules.d/</i> in the package build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>When this parameter is used, <b>dh_installudev</b> looks for and installs files named debian/<i>package</i>.<i>name</i>.udev instead of the usual debian/<i>package</i>.udev.</dd> 
<dt><b>--priority=</b><i>priority</i></dt> 
<dd>Sets the priority the file. Default is 60.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
