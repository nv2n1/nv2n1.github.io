---
title: "umoci-raw-unpack(1)"
name: "umoci-raw-unpack"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-raw-unpack/"
description: "umoci raw unpack – Unpacks an OCI image tag into a root filesystem"
---

<p>Aleksa Sarai SEPTEMBER 2018</p> <h2>NAME</h2>
<p>umoci raw unpack - Unpacks an OCI image tag into a root filesystem</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci raw unpack [umoci-unpack(1) flags] rootfs</code></pre><h2>DESCRIPTION</h2>
<p>Extracts all of the layers (deterministically) to a root filesystem at path <i>rootfs</i>. This path <i>must not</i> already exist.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1), while the options for this particular subcommand are identical to <b>umoci-unpack</b>(1) with the exception that the <i>rootfs</i> path is provided rather than a <i>bundle</i> path.</p>

 <h2>EXAMPLE</h2>
<p>The following downloads an image from a <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1) registry using <b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1), unpacks said image to a root filesystem, generates an OCI runtime configuration file with <b>umoci-raw-runtime-config</b>(1) and then creates a new container with <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>

<pre>% skopeo copy docker://opensuse/amd64:42.2 oci:image:latest
# umoci raw unpack --image image rootfs
# umoci raw runtime-config --image image --rootfs rootfs config.json
# runc run ctr
[ container session ]
</pre>

<p>With <b>--rootless</b> it is also possible to do the above example without root privileges. <b>umoci</b> will generate a configuration that works with rootless containers in <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>

<pre>% skopeo copy docker://opensuse/amd64:42.2 oci:image:latest
% umoci raw unpack --image image --rootless rootfs
% umoci raw runtime-config --image image --rootfs rootfs --rootless config.json
% runc --root $HOME/runc run ctr
[ rootless container session ]
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-raw-runtime-config</b>(1), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8)</p>
