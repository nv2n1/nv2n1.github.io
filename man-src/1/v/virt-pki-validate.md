---

title: "virt-pki-validate(1)"
name: "virt-pki-validate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-pki-validate/"
description: "virt-pki-validate – validate libvirt PKI files are configured correctly"
---

<p>virt-pki-validate - validate libvirt PKI files are configured correctly</p> <h2>SYNOPSIS</h2>
<pre><code>virt-pki-validate [OPTION] [trust|server|client]</code></pre><h2>DESCRIPTION</h2>
<p>This tool validates that the necessary PKI files are configured for a secure libvirt server or client using the TLS encryption protocol. It will report any missing certificate or key files on the host. It should be run as root to ensure it can read all the necessary files</p>
<p>With no arguments it will check the trusted CA config, the server config and the client config. The optional positional argument can be used to restrict the checks to just one of these three sets.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information then exit.</p> <h2>EXIT STATUS</h2>
<p>Upon successful validation, an exit status of 0 will be set. Upon failure a non-zero status will be set.</p> <h2>AUTHOR</h2>
<p>Daniel Veillard, Daniel P. Berrangé</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2024 by Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-pki-validate</b> is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), online PKI setup instructions &lt;https://libvirt.org/remote.html&gt;, &lt;https://libvirt.org/&gt;</p>
