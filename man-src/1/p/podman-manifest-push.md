---
title: "podman-manifest-push(1)"
name: "podman-manifest-push"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-push/"
description: "podman-manifest-push – Push a manifest list or image index to a registry"
---

<p>podman-manifest-push – Push a manifest list or image index to a registry</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest push [options] listnameorindexname [destination]</code></pre><h2>DESCRIPTION</h2>
<p>Pushes a manifest list or image index to a registry.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID and the digest of the image's manifest.</p>
 <h2>OPTIONS</h2> <h3><b>--add-compression</b>=<i>compression</i></h3>
<p>Makes sure that requested compression variant for each platform is added to the manifest list keeping original instance intact in the same manifest list. Supported values are (<b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>). Following flag can be used multiple times.</p>

<p>Note that <b>--compression-format</b> controls the compression format of each instance in the manifest list. <b>--add-compression</b> will add another variant for each instance in the list with the specified compressions. <b>--compression-format</b> gzip <b>--add-compression</b> zstd will push a manifest list with each instance being compressed with gzip plus an additional variant of each instance being compressed with zstd.</p>
 <h3><b>--all</b></h3>
<p>Push the images mentioned in the manifest list or image index, in addition to the list or index itself. (Default true)</p>
 <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--compression-format</b>=<b>gzip</b> | <i>zstd</i> | <i>zstd:chunked</i></h3>
<p>Specifies the compression format to use. Supported values are: <b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>. The default is <b>gzip</b> unless overridden in the containers.conf file. <b>zstd:chunked</b> is incompatible with encrypting images, and will be treated as <b>zstd</b> with a warning in that case.</p>
 <h3><b>--compression-level</b>=<i>level</i></h3>
<p>Specifies the compression level to use. The value is specific to the compression algorithm used, e.g. for zstd the accepted values are in the range 1-20 (inclusive) with a default of 3, while for gzip it is 1-9 (inclusive) and has a default of 5.</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--digestfile</b>=<i>Digestfile</i></h3>
<p>After copying the image, write the digest of the resulting image to the file.</p>
 <h3><b>--force-compression</b></h3>
<p>If set, push uses the specified compression algorithm even if the destination contains a differently-compressed variant already. Defaults to <b>true</b> if <b>--compression-format</b> is explicitly specified on the command-line, <b>false</b> otherwise.</p>
 <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Manifest list type (oci or v2s2) to use when pushing the list (default is oci).</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>When writing the manifest, suppress progress output</p>
 <h3><b>--remove-signatures</b></h3>
<p>Don't copy signatures when pushing images.</p>
 <h3><b>--rm</b></h3>
<p>Delete the manifest list or image index from local storage if pushing succeeds.</p>
 <h3><b>--sign-by</b>=<i>fingerprint</i></h3>
<p>Sign the pushed images with a “simple signing” signature using the specified key. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sign-by-sigstore</b>=<i>param-file</i></h3>
<p>Add a sigstore signature based on further options specified in a container's sigstore signing parameter file <i>param-file</i>. See containers-sigstore-signing-params.yaml(5) for details about the file format.</p>
 <h3><b>--sign-by-sigstore-private-key</b>=<i>path</i></h3>
<p>Sign the pushed images with a sigstore signature using a private key at the specified path. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sign-by-sq-fingerprint</b>=<i>fingerprint</i></h3>
<p>Add a “simple signing” signature using a Sequoia-PGP key with the specified fingerprint. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sign-passphrase-file</b>=<i>path</i></h3>
<p>If signing the image (using <b>--sign-by</b>, <b>sign-by-sq-fingerprint</b> or <b>--sign-by-sigstore-private-key</b>), read the passphrase to use from the specified path.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>DESTINATION</h2>
<p>DESTINATION is the location the container image is pushed to. It supports all transports from <b>containers-transports(5)</b>. If no transport is specified, the <b>docker</b> (i.e., container registry) transport is used. For remote clients, including Mac and Windows (excluding WSL2) machines, <b>docker</b> is the only supported transport.</p>
 <h2>EXAMPLES</h2>
<p>Push manifest list to container registry:</p>

<pre>podman manifest push mylist:v1.11 docker://registry.example.org/mylist:v1.11
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b>, <b>containers-transports(5)</b></p>
