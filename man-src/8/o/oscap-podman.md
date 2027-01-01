---
title: "oscap-podman(8)"
name: "oscap-podman"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-podman/"
description: "oscap-podman – Tool for offline SCAP evaluation of Podman container images and Podman containers"
---

<p>oscap-podman – Tool for offline SCAP evaluation of Podman container images and Podman containers</p> <h2>DESCRIPTION</h2>
<p>oscap-podman runs oscap tool on a given container image or container.</p>
<p>This script cannot run in rootless mode.</p>
 <h2>USAGE</h2>
<p>Usage of the tool mimics usage and options of <a href="/docs/linux/man/8-oscap/">oscap</a>(8) tool.</p>
 <h3>Compliance scan of Podman container image:</h3>
<p>oscap-podman [--oscap=&lt;OSCAP_BINARY&gt;] IMAGE_NAME OSCAP_ARGUMENT [OSCAP_ARGUMENT...]</p>
 <h3>Compliance scan of Podman container:</h3>
<p>oscap-podman [--oscap=&lt;OSCAP_BINARY&gt;] CONTAINER_NAME OSCAP_ARGUMENT [OSCAP_ARGUMENT...]</p>
<p>Refer to <a href="/docs/linux/man/8-oscap/">oscap</a>(8) to learn about OSCAP_ARGUMENT options.</p>
 <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
</pre> <h2>AUTHORS</h2>
<pre>Jan Černý &lt;jcerny@redhat.com&gt;</pre>
