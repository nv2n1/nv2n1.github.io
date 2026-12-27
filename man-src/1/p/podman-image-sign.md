---
title: "podman-image-sign(1)"
name: "podman-image-sign"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-sign/"
description: "podman-image-sign – Create a signature for an image"
---

<p>podman-image-sign – Create a signature for an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image sign [options] image [image ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman image sign</b> creates a local signature for one or more local images that have been pulled from a registry. The signature is written to a directory derived from the registry configuration files in <b>$HOME/.config/containers/registries.d</b> if it exists, otherwise <b>/etc/containers/registries.d</b> (unless overridden at compile-time), see <b>containers-registries.d(5)</b> for more information. By default, the signature is written into <b>/var/lib/containers/sigstore</b> for root and <b>$HOME/.local/share/containers/sigstore</b> for non-root users</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Sign all the manifests of the multi-architecture image (default false).</p>
 <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--directory</b>, <b>-d</b>=<i>dir</i></h3>
<p>Store the signatures in the specified directory. Default: /var/lib/containers/sigstore</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement.</p>
 <h3><b>--sign-by</b>=<i>identity</i></h3>
<p>Override the default identity of the signature.</p>
 <h2>EXAMPLES</h2>
<p>Sign the busybox image with the identity of foo@bar.com with a user's keyring and save the signature in /tmp/signatures/.</p>

<pre>   $ sudo podman image sign --sign-by foo@bar.com --directory /tmp/signatures docker://privateregistry.example.com/foobar
   $ sudo podman image sign --authfile=/tmp/foobar.json --sign-by foo@bar.com --directory /tmp/signatures docker://privateregistry.example.com/foobar
</pre>
 <h2>RELATED CONFIGURATION</h2>
<p>The write (and read) location for signatures is defined in YAML-based configuration files in /etc/containers/registries.d/ for root, or $HOME/.config/containers/registries.d for non-root users. When signing an image, Podman uses those configuration files to determine where to write the signature based on the name of the originating registry or a default storage value unless overridden with the --directory option. For example, consider the following configuration file.</p>

<pre>docker:
  privateregistry.example.com:
    sigstore: file:///var/lib/containers/sigstore
</pre>

<p>When signing an image preceded with the registry name 'privateregistry.example.com', the signature is written into sub-directories of /var/lib/containers/sigstore/privateregistry.example.com. The use of 'sigstore' also means the signature is 'read' from that same location on a pull-related function.</p>
 <h2>SEE ALSO</h2>
<p><b>containers-certs.d(5)</b>, <b>containers-registries.d(5)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Qi Wang (qiwan at redhat dot com)</p>
