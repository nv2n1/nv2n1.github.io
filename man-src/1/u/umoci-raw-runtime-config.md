---
title: "umoci-raw-runtime-config(1)"
name: "umoci-raw-runtime-config"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-raw-runtime-config/"
description: "umoci raw runtime-config – Generate an OCI runtime configuration for an image"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci raw runtime-config - Generate an OCI runtime configuration for an image</p>

 <h2>SYNOPSIS</h2>
<p>umoci raw runtime-config --image=image[:tag] [--rootfs=rootfs] [--rootless] config</p><p>umoci raw config --image=image[:tag] [--rootfs=rootfs] [--rootless] config</p><h2>DESCRIPTION</h2>
<p>Generate a new OCI runtime configuration from an image, without extracting the rootfs of said image. The configuration is written to the path given by <i>config</i>, overwriting it if it exists already. This is one of the operations done by <b>umoci-unpack</b>(1) when generating the runtime bundle, but because of the overhead of extracting a root filesystem, <b>umoci-unpack</b>(1) is not practical to be used many times if the user doesn't actually want to use the root filesystem. Some fields require a root filesystem as a &quot;source of truth&quot;, and a source root filesystem can be specified using <b>--rootfs</b>. The other flags have the same effects as with <b>umoci-unpack</b>(1).</p>

<p>Note however that the output of <b>umoci-raw-runtime-config</b>(1) is not necessarily identical to the output from <b>umoci-unpack</b>(1). This is especially true if <b>--rootfs</b> is not specified, which results in <b>umoci</b>(1) leaving fields in the runtime spec to their defaults if computing their values would require using the root filesystem as a source-of-truth.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The OCI image tag which will be extracted to the <i>bundle</i>. <i>image</i> must be a <br/> path to a valid OCI image and <i>tag</i> must be a valid tag in the image. If <br/> <i>tag</i> is not provided it defaults to &quot;latest&quot;.</p>

<p><b>--rootfs</b>=<i>rootfs</i> <br/> Use <i>rootfs</i> as a secondary source of truth when generating the runtime <br/> configuration (this is especially important for <i>Config.User</i> conversion). If <br/> unspecified, any runtime fields that require a secondary source of truth to <br/> be filled with be left in their default values. This may result in <br/> discrepancies between the output of <b>umoci-unpack</b>(1) and <br/> <b>umoci-raw-runtime-config</b>(1).</p>

<p><b>--rootless</b> <br/> Generate a rootless container configuration, similar to the configuration <br/> produced by <b>umoci-unpack</b>(1) when provided the <b>--rootless</b> flag.</p>

 <h2>EXAMPLE</h2>
<p>The following downloads an image from a <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1) registry using <b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1) and then generates the <i>config.json</i> for that image.</p>

<pre>% skopeo copy docker://opensuse/amd64:42.2 oci:image:latest
% umoci raw runtime-config --image image:latest config.json
</pre>

<p>If a root filesystem is already present, it is possible to specify it with the <b>--rootfs</b> flag. This will source the root filesystem for conversion operations that necessitate it.</p>

<pre>% skopeo copy docker://opensuse/amd64:42.2 oci:image:latest
# umoci unpack --image image bundle
% umoci raw runtime-config --image image --rootfs bundle/rootfs config.json
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-repack</b>(1), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8)</p>
