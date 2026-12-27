---
title: "virt-pki-query-dn(1)"
name: "virt-pki-query-dn"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-pki-query-dn/"
description: "virt-pki-query-dn – extract Distinguished Name from a PEM certificate"
---

<p>virt-pki-query-dn - extract Distinguished Name from a PEM certificate</p> <h2>SYNOPSIS</h2>
<pre><code>virt-pki-query-dn [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Extract Distinguished Name from a PEM certificate.</p>
<p>The output is meant to be used in the <b>tls_allowed_dn_list</b> configuration option in the <b>libvirtd.conf</b> file.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information then exit.</p> <h2>EXIT STATUS</h2>
<p>The exit status will be zero on success, non-zero on failure.</p> <h2>AUTHOR</h2>
<p>Martin Kletzander</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-pki-query-dn</b> is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), <a href="/docs/linux/man/1-virt-pki-validate/">virt-pki-validate</a>(1), online PKI setup instructions &lt;https://libvirt.org/remote.html&gt;, &lt;https://libvirt.org/&gt;</p>
