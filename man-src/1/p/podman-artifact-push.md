---
title: "podman-artifact-push(1)"
name: "podman-artifact-push"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-push/"
description: "podman-artifact-push – Push an OCI artifact from local storage to an image registry"
---

<p>podman-artifact-push – Push an OCI artifact from local storage to an image registry</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact push [options] image</code></pre><h2>DESCRIPTION</h2>
<p>Pushes an artifact from the local artifact store to an image registry.</p>

<pre># Push artifact to a container registry
$ podman artifact push quay.io/artifact/foobar1:latest
</pre>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--digestfile</b>=<i>Digestfile</i></h3>
<p>After copying the image, write the digest of the resulting image to the file.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>When writing the output image, suppress progress output</p>
 <h3><b>--retry</b>=<i>attempts</i></h3>
<p>Number of times to retry pulling or pushing images between the registry and local storage in case of failure. Default is <b>3</b>.</p>
 <h3><b>--retry-delay</b>=<i>duration</i></h3>
<p>Duration of delay between retry attempts when pulling or pushing images between the registry and local storage in case of failure. The default is to start at two seconds and then exponentially back off. The delay is used when this value is set, and no exponential back off occurs.</p>
 <h3><b>--sign-by</b>=<i>key</i></h3>
<p>Add a “simple signing” signature at the destination using the specified key. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sign-by-sigstore</b>=<i>param-file</i></h3>
<p>Add a sigstore signature based on further options specified in a container's sigstore signing parameter file <i>param-file</i>. See containers-sigstore-signing-params.yaml(5) for details about the file format.</p>
 <h3><b>--sign-by-sigstore-private-key</b>=<i>path</i></h3>
<p>Add a sigstore signature at the destination using a private key at the specified path. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sign-by-sq-fingerprint</b>=<i>fingerprint</i></h3>
<p>Add a “simple signing” signature using a Sequoia-PGP key with the specified fingerprint. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sign-passphrase-file</b>=<i>path</i></h3>
<p>If signing the image (using <b>--sign-by</b>, <b>sign-by-sq-fingerprint</b> or <b>--sign-by-sigstore-private-key</b>), read the passphrase to use from the specified path.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>EXAMPLE</h2>
<p>Push the specified image to a container registry:</p>

<pre>$ podman artifact push quay.io/baude/artifact:single
Getting image source signatures
Copying blob 3ddc0a3cdb61 done   |
Copying config 44136fa355 done   |
Writing manifest to image destination
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b>, <b>podman-pull(1)</b>, <b>podman-login(1)</b>, <b>containers-certs.d(5)</b></p>
 <h2>HISTORY</h2>
<p>Jan 2025, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
