---
title: "podman-image-push(1)"
name: "podman-image-push"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-push/"
description: "podman-push – Push an image, manifest list or image index from local storage to elsewhere"
---

<p>podman-push – Push an image, manifest list or image index from local storage to elsewhere</p>
 <h2>SYNOPSIS</h2>
<p>podman push [options] image [destination]</p><p>podman image push [options] image [destination]</p><h2>DESCRIPTION</h2>
<p>Pushes an image, manifest list or image index from local storage to a specified destination.</p>
 <h2>Image storage</h2>
<p>Images are pushed from those stored in local image storage.</p>
 <h2>DESTINATION</h2>
<p>DESTINATION is the location the container image is pushed to. It supports all transports from <b>containers-transports(5)</b>. If no transport is specified, the <b>docker</b> (i.e., container registry) transport is used. For remote clients, including Mac and Windows (excluding WSL2) machines, <b>docker</b> is the only supported transport.</p>

<pre># Push to a container registry
$ podman push quay.io/podman/stable
# Push to a container registry via the docker transport
$ podman push docker://quay.io/podman/stable
# Push to a container registry with another tag
$ podman push myimage quay.io/username/myimage
# Push to a local directory
$ podman push myimage dir:/tmp/myimage
# Push to a tarball in the docker-archive format
$ podman push myimage docker-archive:/tmp/myimage
# Push to a local docker daemon
$ sudo podman push myimage docker-daemon:docker.io/library/myimage:33
# Push to a tarball in the OCI format
$ podman push myimage oci-archive:/tmp/myimage
</pre>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--compress</b></h3>
<p>Compress tarball image layers when pushing to a directory using the 'dir' transport. (default is same compression type, compressed or uncompressed, as source)</p>

<p>Note: This flag can only be set when using the <b>dir</b> transport</p>
 <h3><b>--compression-format</b>=<b>gzip</b> | <i>zstd</i> | <i>zstd:chunked</i></h3>
<p>Specifies the compression format to use. Supported values are: <b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>. The default is <b>gzip</b> unless overridden in the containers.conf file. <b>zstd:chunked</b> is incompatible with encrypting images, and will be treated as <b>zstd</b> with a warning in that case.</p>
 <h3><b>--compression-level</b>=<i>level</i></h3>
<p>Specifies the compression level to use. The value is specific to the compression algorithm used, e.g. for zstd the accepted values are in the range 1-20 (inclusive) with a default of 3, while for gzip it is 1-9 (inclusive) and has a default of 5.</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--digestfile</b>=<i>Digestfile</i></h3>
<p>After copying the image, write the digest of the resulting image to the file.</p>
 <h3><b>--disable-content-trust</b></h3>
<p>This is a Docker-specific option to disable image verification to a container registry and is not supported by Podman. This option is a NOOP and provided solely for scripting compatibility.</p>
 <h3><b>--encrypt-layer</b>=<i>layer(s)</i></h3>
<p>Layer(s) to encrypt: 0-indexed layer indices with support for negative indexing (e.g. 0 is the first layer, -1 is the last layer). If not defined, encrypts all layers if encryption-key flag is specified.</p>
 <h3><b>--encryption-key</b>=<i>key</i></h3>
<p>The [protocol:keyfile] specifies the encryption protocol, which can be JWE (RFC7516), PGP (RFC4880), and PKCS7 (RFC2315) and the key material required for image encryption. For instance, jwe:/path/to/key.pem or pgp:admin@example.com or pkcs7:/path/to/x509-file.</p>
 <h3><b>--force-compression</b></h3>
<p>If set, push uses the specified compression algorithm even if the destination contains a differently-compressed variant already. Defaults to <b>true</b> if <b>--compression-format</b> is explicitly specified on the command-line, <b>false</b> otherwise.</p>
 <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Manifest Type (oci, v2s2, or v2s1) to use when pushing an image.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>When writing the output image, suppress progress output</p>
 <h3><b>--remove-signatures</b></h3>
<p>Discard any pre-existing signatures in the image.</p>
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
 <h2>EXAMPLES</h2>
<p>Push the specified image to a local directory:</p>

<pre># podman push imageID dir:/path/to/image
</pre>

<p>Push the specified image to a local directory in OCI format:</p>

<pre># podman push imageID oci-archive:/path/to/layout:image:tag
</pre>

<p>Push the specified image to a container registry:</p>

<pre># podman push imageID docker://registry.example.com/repository:tag
</pre>

<p>Push the specified image to a container registry and save the digest in the specified file:</p>

<pre># podman push --digestfile=/tmp/mydigest imageID docker://registry.example.com/repository:tag
</pre>

<p>Push the specified image into the local Docker daemon container store:</p>

<pre># podman push imageID docker-daemon:image:tag
</pre>

<p>Push the specified image with a different image name using credentials from an alternate authfile path:</p>

<pre># podman push --authfile temp-auths/myauths.json alpine docker://docker.io/umohnani/alpine
Getting image source signatures
Copying blob sha256:5bef08742407efd622d243692b79ba0055383bbce12900324f75e56f589aedb0
 4.03 MB / 4.03 MB [========================================================] 1s
Copying config sha256:ad4686094d8f0186ec8249fc4917b71faa2c1030d7b5a025c29f26e19d95c156
 1.41 KB / 1.41 KB [========================================================] 1s
Writing manifest to image destination
Storing signatures
</pre>

<p>Push the specified image to a local directory as an OCI image:</p>

<pre># podman push --format oci registry.access.redhat.com/rhel7 dir:rhel7-dir
Getting image source signatures
Copying blob sha256:9cadd93b16ff2a0c51ac967ea2abfadfac50cfa3af8b5bf983d89b8f8647f3e4
 71.41 MB / 71.41 MB [======================================================] 9s
Copying blob sha256:4aa565ad8b7a87248163ce7dba1dd3894821aac97e846b932ff6b8ef9a8a508a
 1.21 KB / 1.21 KB [========================================================] 0s
Copying config sha256:f1b09a81455c351eaa484b61aacd048ab613c08e4c5d1da80c4c46301b03cf3b
 3.01 KB / 3.01 KB [========================================================] 0s
Writing manifest to image destination
Storing signatures
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pull(1)</b>, <b>podman-login(1)</b>, <b>containers-certs.d(5)</b>, <b>containers-registries.conf(5)</b>, <b>containers-transports(5)</b></p>
 <h3>Troubleshooting</h3>
<p>See podman-troubleshooting(7) for solutions to common issues.</p>
