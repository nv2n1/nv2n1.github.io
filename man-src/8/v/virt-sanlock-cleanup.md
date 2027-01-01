---
title: "virt-sanlock-cleanup(8)"
name: "virt-sanlock-cleanup"
section: "8"
letter: "v"
url: "/docs/linux/man/8-virt-sanlock-cleanup/"
description: "virt-sanlock-cleanup – remove stale sanlock resource lease files"
---

<p>virt-sanlock-cleanup - remove stale sanlock resource lease files</p> <h2>SYNOPSIS</h2>
<pre><code>virt-sanlock-cleanup</code></pre><h2>DESCRIPTION</h2>
<p>This tool removes any resource lease files created by the sanlock lock manager plugin. The resource lease files only need to exist on disks when a guest using the resource is active. This script reclaims the disk space used by resources which are not currently active.</p> <h2>EXIT STATUS</h2>
<p>Upon successful processing of leases cleanup, an exit status of 0 will be set. Upon fatal error a non-zero status will be set.</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrangé</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011, 2013 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-sanlock-cleanup</b> is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), online instructions &lt;https://libvirt.org/kbase/locking.html&gt;, &lt;https://libvirt.org/&gt;</p>
