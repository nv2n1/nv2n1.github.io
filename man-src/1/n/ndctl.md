---

title: "ndctl(1)"
name: "ndctl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl/"
description: "ndctl – Manage \"libnvdimm\" subsystem devices (Non-volatile Memory)"
---

<p>ndctl – Manage &quot;libnvdimm&quot; subsystem devices (Non-volatile Memory)</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl [--version] [--help] [OPTIONS] COMMAND [ARGS]</code></pre><h2>OPTIONS</h2>
<p>-v, --version</p>
<p>Display ndctl version.</p>
<p>-h, --help</p>
<p>Run ndctl help command.</p> <h2>DESCRIPTION</h2>
<p>ndctl is utility for managing the &quot;libnvdimm&quot; kernel subsystem. The &quot;libnvdimm&quot; subsystem defines a kernel device model and control message interface for platform NVDIMM resources like those defined by the ACPI 6.0 NFIT (NVDIMM Firmware Interface Table). Operations supported by the tool include, provisioning capacity (namespaces), as well as enumerating/enabling/disabling the devices (dimms, regions, namespaces) associated with an NVDIMM bus.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a>(1), <a href="/docs/linux/man/1-ndctl-destroy-namespace/">ndctl-destroy-namespace</a>(1), ndctl-check-namespace(1), <a href="/docs/linux/man/1-ndctl-enable-region/">ndctl-enable-region</a>(1), <a href="/docs/linux/man/1-ndctl-disable-region/">ndctl-disable-region</a>(1), ndctl-enable-dimm(1), ndctl-disable-dimm(1), <a href="/docs/linux/man/1-ndctl-enable-namespace/">ndctl-enable-namespace</a>(1), <a href="/docs/linux/man/1-ndctl-disable-namespace/">ndctl-disable-namespace</a>(1), <a href="/docs/linux/man/1-ndctl-zero-labels/">ndctl-zero-labels</a>(1), <a href="/docs/linux/man/1-ndctl-read-labels/">ndctl-read-labels</a>(1), ndctl-inject-error(1), <a href="/docs/linux/man/1-ndctl-list/">ndctl-list</a>(1), <i>LIBNVDIMM</i> &lt;https://www.kernel.org/doc/Documentation/nvdimm/nvdimm.txt&gt; Overview&quot; , <i>NVDIMM Driver</i> &lt;http://pmem.io/documents/NVDIMM_Driver_Writers_Guide.pdf&gt; Writer’s Guide&quot;</p>
