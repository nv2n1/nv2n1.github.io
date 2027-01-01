---
title: "virt-ssh-helper(8)"
name: "virt-ssh-helper"
section: "8"
letter: "v"
url: "/docs/linux/man/8-virt-ssh-helper/"
description: "virt-ssh-helper – libvirt socket proxy"
---

<p>virt-ssh-helper - libvirt socket proxy</p> <h2>SYNOPSIS</h2>
<pre><code>virt-ssh-helper [OPTION]... URI</code></pre><h2>DESCRIPTION</h2>
<p><b>virt-ssh-helper</b> is an internal tool used to handle connections coming from remote clients, and it's not intended to be called directly by the user.</p> <h2>OPTIONS</h2>
<p><i>URI</i></p>
<p>Local libvirt URI to connect the remote client to.</p>
<p><b>-r</b>, <b>--readonly</b></p>
<p>Make the connection read-only.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information then exit.</p> <h2>EXIT STATUS</h2>
<p>The exit status will be zero on success, non-zero on failure.</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrangé</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-ssh-helper</b> is distributed under the terms of the GNU LGPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), &lt;https://libvirt.org/&gt;</p>
