---
title: "podman-manifest-inspect(1)"
name: "podman-manifest-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-inspect/"
description: "podman-manifest-inspect – Display a manifest list or image index"
---

<p>podman-manifest-inspect – Display a manifest list or image index</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest inspect [options] listnameorindexname</code></pre><h2>DESCRIPTION</h2>
<p>Displays the manifest list or image index stored using the specified image name.</p>
 <h2>RETURN VALUE</h2>
<p>A formatted JSON representation of the manifest list or image index.</p>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>EXAMPLES</h2>
<p>Inspect the manifest of mylist:v1.11.</p>

<pre>podman manifest inspect mylist:v1.11
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b></p>
