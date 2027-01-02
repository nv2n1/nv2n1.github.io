---
title: "virt-qemu-qmp-proxy(1)"
name: "virt-qemu-qmp-proxy"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-qemu-qmp-proxy/"
description: "virt-qemu-qmp-proxy – Expose a QMP proxy server for a libvirt QEMU guest"
---

<p>virt-qemu-qmp-proxy - Expose a QMP proxy server for a libvirt QEMU guest</p> <h2>SYNOPSIS</h2>
<pre><code>virt-qemu-qmp-proxy [OPTION]... DOMAIN QMP-SOCKET-PATH</code></pre><h2>DESCRIPTION</h2>
<p>This tool provides a way to expose a QMP proxy server that communicates with a QEMU guest managed by libvirt. This enables standard QMP client tools to interact with libvirt managed guests.</p>
<p><b>NOTE: use of this tool will result in the running QEMU guest being</b> <b>marked as tainted.</b> It is strongly recommended that this tool <i>only be</i> <i>used to send commands which query information</i> about the running guest. If this tool is used to make changes to the state of the guest, this may have negative interactions with the QEMU driver, resulting in an inability to manage the guest operation thereafter, and in the worst case <b>potentially lead to data loss or corruption</b>.</p>
<p>The <b>virt-qemu-qmp-proxy</b> program will listen on a UNIX socket for incoming client connections, and run the QMP protocol over the connection. Any commands received will be sent to the running libvirt guest, and replies sent back.</p>
<p>The <b>virt-qemu-qmp-proxy</b> program may be interrupted (eg Ctrl-C) when it is no longer required. The libvirt QEMU guest will continue running.</p> <h2>OPTIONS</h2>
<p><i>DOMAIN</i></p>
<p>The ID or UUID or Name of the libvirt QEMU guest.</p>
<p><i>QMP-SOCKET-PATH</i></p>
<p>The filesystem path at which to run the QMP server, listening for incoming connections.</p>
<p><b>-c</b> <i>CONNECTION-URI</i> <b>--connect</b>=<i>CONNECTION-URI</i></p>
<p>The URI for the connection to the libvirt QEMU driver. If omitted, a URI will be auto-detected.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Run in verbose mode, printing all QMP commands and replies that are handled.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display the command line help.</p> <h2>EXIT STATUS</h2>
<p>Upon successful shutdown, an exit status of 0 will be set. Upon failure a non-zero status will be set.</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrangé</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2022 by Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-qemu-qmp-proxy</b> is distributed under the terms of the GNU LGPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), &lt;https://libvirt.org/&gt;, QMP reference &lt;https://www.qemu.org/docs/master/interop/qemu-qmp-ref.html&gt;</p>
