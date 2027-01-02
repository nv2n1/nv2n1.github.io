---
title: "autopkgtest-virt-null(1)"
name: "autopkgtest-virt-null"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-null/"
description: "autopkgtest-virt-null – autopkgtest null virtualisation server"
---

<p>autopkgtest-virt-null – autopkgtest null virtualisation server</p> <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [...] -- null [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-virt-null</b> provides a dummy autopkgtest virtualisation server which does not actually offer any kind of separation between host and testbed.</p>
<p>Normally <b>autopkgtest-virt-null</b> will be invoked by <b>autopkgtest</b>.</p>
<p>There is of course no locking; nothing prevents multiple simultaneous programs from invoking <b>autopkgtest-virt-null</b> so as to reuse the same system as a testbed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enables debugging output. Probably not hugely interesting.  </dd> 
<dt><b>--fake-capability</b><i> CAPABILITY</i></dt> 
<dd>Advertise <i>CAPABILITY</i> in the list of capabilities, regardless of whether the capability is implemented. Note that this is hazardous - tests may malfunction, or even mess up the system. <p>In autopkgtest 5.47 and earlier, autopkgtest-virt-null falsely advertises <b>isolation-machine</b>. This option can be used to restore that behaviour: <b>--fake-capability=isolation-machine</b>.</p>  </dd> 
<dt><b>--retain-tmp</b></dt> 
<dd>Do not delete the temporary directory on exit. When using this option you should probably set <b>TMPDIR</b> since that's where the directory is created.  </dd>
</dl> <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-virt-null</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2007 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
