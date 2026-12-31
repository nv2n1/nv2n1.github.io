---
title: "globus-gridftp-server-setup-chroot(8)"
name: "globus-gridftp-server-setup-chroot"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-gridftp-server-setup-chroot/"
description: "globus-gridftp-server-setup-chroot – Set up a chroot for the Globus GridFTP server"
---

<p>globus-gridftp-server-setup-chroot – Set up a chroot for the Globus GridFTP server</p> <h2>SYNOPSIS</h2>
<pre><code>globus-gridftp-server-setup-chroot [-h] [-c CERT-DIR] -r NEW-CHROOT</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-gridftp-server-setup-chroot</b> program creates a chroot directory tree that can be used for the <b><a href="/docs/linux/man/8-globus-gridftp-server/">globus-gridftp-server</a></b>(8). This chroot contains a copy of essential POSIX devices in dev; hosts, group, passwd, and grid-security configuration files in etc; and a temporary file directory in tmp.</p>
<p>The <i>-c CERT-DIR</i> option copies certificate files from a different directory than the default [/etc/grid-security/certificates].</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print short usage and exit</p>
<p><b>-r NEW-CHROOT</b></p>
<p>Specify the new chroot directory to create.</p>
<p><b>-c CERT-DIR</b></p>
<p>Specify the trusted certificate dir source.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>Successful program execution.</p>
<p>1</p>
<p>Error</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2015 University of Chicago</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-globus-gridftp-server/">globus-gridftp-server</a></b>(8)</p>
