---
title: "virt-qemu-run(1)"
name: "virt-qemu-run"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-qemu-run/"
description: "virt-qemu-run – Run a standalone QEMU guest"
---

<p>virt-qemu-run - Run a standalone QEMU guest</p> <h2>SYNOPSIS</h2>
<pre><code>virt-qemu-run [OPTION]... GUEST-XML-FILE</code></pre><h2>DESCRIPTION</h2>
<p>This tool provides a way to run a standalone QEMU guest such that it is completely independent of libvirtd. It makes use of the embedded QEMU driver support to run the VM placing files under an isolated directory tree. When the guest is run with this tool it is invisible to libvirtd and thus also invisible to other libvirt tools such as virsh.</p>
<p>The <b>virt-qemu-run</b> program will run the QEMU virtual machine, and then block until the guest OS shuts down, at which point it will exit.</p>
<p>If the <b>virt-qemu-run</b> program is interrupted (eg Ctrl-C) it will immediately terminate the virtual machine without giving the guest OS any opportunity to gracefully shutdown.</p>
<p><b>NOTE: this tool is currently considered experimental.</b> Its usage and behaviour is still subject to change in future libvirt releases. For further information on its usage consult the QEMU driver documentation &lt;https://libvirt.org/drvqemu.html#embedded-driver&gt;.</p> <h2>OPTIONS</h2>
<p><i>GUEST-XML-FILE</i></p>
<p>The full path to the XML file describing the guest virtual machine to be booted.</p>
<p><b>-r</b> <i>DIR</i>, <b>--root</b>=<i>DIR</i></p>
<p>Specify the root directory to use for storing state associated with the virtual machine. The caller is responsible for deleting this directory when it is no longer required.</p>
<p>If this parameter is omitted, then a random temporary directory will be created, and its contents be automatically deleted at VM shutdown.</p>
<p><b>-s</b> <i>SECRET-XML-FILE</i>,<i>SECRET-VALUE-FILE</i>, <b>--secret</b>=<i>SECRET-XML-FILE</i>,<i>SECRET-VALUE-FILE</i></p>
<p>Specify a secret to be loaded into the secret driver. <i>SECRET-XML-FILE</i> is a path to the XML description of the secret, whose UUID should match a secret referenced in the guest domain XML. <i>SECRET-VALUE-FILE</i> is a path containing the raw value of the secret.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Display verbose information about startup.</p>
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
<p>Copyright (C) 2019 by Red Hat, Inc.</p> <h2>LICENSE</h2>
<p><b>virt-run-qemu</b> is distributed under the terms of the GNU LGPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), &lt;https://libvirt.org/&gt;</p>
