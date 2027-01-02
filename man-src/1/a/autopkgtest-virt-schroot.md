---
title: "autopkgtest-virt-schroot(1)"
name: "autopkgtest-virt-schroot"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-schroot/"
description: "autopkgtest-schroot – autopkgtest virtualisation server using a schroot"
---

<p>autopkgtest-schroot – autopkgtest virtualisation server using a schroot</p> <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [...] -- schroot [options] schroot-name</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-schroot</b> provides an autopkgtest virtualisation server using a schroot. Normally <b>autopkgtest-schroot</b> will be invoked by <b>autopkgtest</b>.</p>
<p>The schroot name to use must be specified. <b>Only</b> use this with schroots that provide temporary sessions, i. e. with <b>type=file</b> or <b>type=directory</b> and a configured <b>union-type</b>. <b>autopkgtest-schroot</b> will refuse to work with a static &quot;directory&quot; type schroot. Note that schroot does not provide significant isolation between the testbed and the host system; if the packages under test are untrusted, then a different virtualisation server is recommended.</p>
<p>You can use <b>mk-sbuild</b>(1) to conveniently create schroots.</p>
 <h2>PERMISSIONS</h2>
<p>If you can access the schroot as your user (according to the schroot's <b>users</b>/<b>groups</b> configuration), you should run <b>autopkgtest-schroot (and <b>autopkgtest itself</b>) as normal user, too.</b></p>
<p><b>autopkgtest-schroot</b> reads the schroot configuration (<b>root-users</b>/<b>root-groups</b>) to determine whether it can enter the schroot as root user; if so, it sets the <b>root-on-testbed</b> capability and you can run tests which require building or running as root. If your user is not allowed to do that, you need to run <b>autopkgtest</b> as root instead.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b><i> ID</i><b> | --session-id=</b><i>ID</i></dt> 
<dd>Use a custom schroot session ID. This allows the user to easily identify hung sessions in <b>schroot --list --all-sessions.</b>  </dd> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enables debugging output.  </dd>
</dl> <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-schroot</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>autopkgtest-virt-null</b>(1), <b>schroot</b>(1), <b>mk-sbuild</b>(1).</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2013 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
