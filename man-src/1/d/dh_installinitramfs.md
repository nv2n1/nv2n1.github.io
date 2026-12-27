---
title: "dh_installinitramfs(1)"
name: "dh_installinitramfs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installinitramfs/"
description: "dh_installinitramfs – install initramfs hooks and setup maintscripts"
---

<p>dh_installinitramfs – install initramfs hooks and setup maintscripts</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installinitramfs [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installinitramfs</b> is a debhelper program that is responsible for installing Debian package provided initramfs hooks.</p>
<p>If <b>dh_installinitramfs</b> installs or detects one or more initramfs hooks in the package, then it also automatically generates the noawait trigger <b>update-initframfs</b> command needed to interface with the Debian initramfs system. This trigger is inserted into the packaging by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.initramfs-hook</dt> 
<dd>Assumed to be an initramfs hook that will be installed into <i>usr/share/initramfs-tools/hooks/package</i> in the package build directory. See <b>HOOK SCRIPTS</b> in <b><a href="/docs/linux/man/8-initramfs-tools/">initramfs-tools</a></b>(8) for more information about initramfs hooks.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not add the <b>update-initramfs</b> trigger even if it seems like the package might need it. The option is called <b>--no-scripts</b> for historical reasons as <b>dh_installinitramfs</b> would previously generate maintainer scripts that called <b>update-initramfs -u</b>. <p>Use this option, if you need to interface with the <b>update-initramfs</b> system that is not satisfied by the noawait trigger (e.g. because you need the extra guarantees and head-aches of a await trigger).</p> </dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to triggers file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) <b><a href="/docs/linux/man/8-update-initramfs/">update-initramfs</a></b>(8) <b><a href="/docs/linux/man/8-initramfs-tools/">initramfs-tools</a></b>(8)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
