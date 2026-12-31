---

title: "virt-host-validate(1)"
name: "virt-host-validate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-host-validate/"
description: "virt-host-validate – validate host virtualization setup"
---

<p>virt-host-validate - validate host virtualization setup</p> <h2>SYNOPSIS</h2>
<pre><code>virt-host-validate [OPTIONS...] [HV-TYPE]</code></pre><h2>DESCRIPTION</h2>
<p>This tool validates that the host is configured in a suitable way to run libvirt hypervisor drivers. If invoked without any arguments it will check support for all hypervisor drivers it is aware of. Optionally it can be given a particular hypervisor type (<b>qemu</b>, <b>lxc</b> or <b>bhyve</b>) to restrict the checks to those relevant for that virtualization technology</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b></p>
<p>Display the command version</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display the command line help</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Don't display details of individual checks being performed. Only display output if a check does not pass.</p> <h2>EXIT STATUS</h2>
<p>Upon successful validation, an exit status of 0 will be set. Upon failure a non-zero status will be set.</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrangé</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 by Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-host-validate</b> is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), <a href="/docs/linux/man/1-virt-pki-validate/">virt-pki-validate</a>(1), <a href="/docs/linux/man/1-virt-xml-validate/">virt-xml-validate</a>(1), &lt;https://libvirt.org/&gt;</p>
