---
title: "x2gothinclient_create(8)"
name: "x2gothinclient_create"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gothinclient_create/"
description: "x2gothinclient_create – Creates X2Go Thin Client chroot Environment."
---

<p>x2gothinclient_create – Creates X2Go Thin Client chroot Environment.</p> <h2>SYNOPSIS</h2>
<pre><code>x2gothinclient_create</code></pre><h2>DESCRIPTION</h2>
<p>This helper script creates a bootable X2Go thin client system in a chroot environment.</p>
<p><b>NOTE:</b> Use this script for building your own X2Go TCE. Run this script on your X2Go TCE PXE/Etherboot server (as in your DHCP server's ''next-server'' option).</p>
<p>We highly recommend using a separate server (or virtual machine) for providing chroot environments.</p> <h2>OPTIONS</h2>
<p><b>x2gothinclient_create</b> has no known options.</p> <h2>FILES</h2>
<p>/etc/x2go/x2gothinclient_settings <br/> Configuration file for x2gothinclient_* scripts.</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
