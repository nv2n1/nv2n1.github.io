---
title: "autopkgtest-virt-chroot(1)"
name: "autopkgtest-virt-chroot"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-chroot/"
description: "autopkgtest-virt-chroot – autopkgtest virtualisation server using a chroot"
---

<p>autopkgtest-virt-chroot – autopkgtest virtualisation server using a chroot</p> <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [...] -- chroot [options] [-rgain-root-cmd] /path/to/chroot</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-virt-chroot</b> provides an autopkgtest virtualisation server using a chroot install (or similar).</p>
<p>Normally <b>autopkgtest-virt-chroot</b> will be invoked by <b>autopkgtest</b>.</p>
<p>The chroot directory to use must be specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--gain-root</b>|<b>-r</b> <i>gain-root-cmd</i></dt> 
<dd>Specifies that <b>autopkgtest-virt-chroot</b> can become root (on the host) by prefixing its commands with <i>gain-root-cmd</i>. The command may consist of several words separated by whitespace, in which case words other than the first are supplied as additional arguments to the command; other shell (or other) metacharacters in <i>gain-root-cmd</i> are not interpreted or modified by <b>autopkgtest-virt-chroot</b>. The actual command to be run as root, and its arguments, are supplied as additional (separate) arguments to <i>gain-root-cmd</i>. <p>Root privilege is needed, to successfully run <b><a href="/docs/linux/man/8-chroot/">chroot</a></b>(8), if the chroot to use is specified as an absolute path. The default is not to take any special action when root will be needed, in which case for an absolute path chroot, <b>autopkgtest-virt-chroot</b> must be started as root.</p> </dd> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enables debugging output. Probably not hugely interesting.  </dd>
</dl> <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-virt-chroot</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>autopkgtest-schroot</b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2007 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
