---
title: "buildah-manifest-push(1)"
name: "buildah-manifest-push"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-push/"
description: "buildah-manifest-push – Push a manifest list or image index to a registry."
---

<p>buildah-manifest-push – Push a manifest list or image index to a registry.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest push [options...] listNameOrIndexName transport:details</code></pre><h2>DESCRIPTION</h2>
<p>Pushes a manifest list or image index to a registry.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID and the digest of the image's manifest.</p>
 <h2>OPTIONS</h2>
<p><b>--add-compression</b> <i>compression</i></p>

<p>Makes sure that requested compression variant for each platform is added to the manifest list keeping original instance intact in the same manifest list. Supported values are (<b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>)</p>

<p>Note: This is different than <b>--compression</b> which replaces the instance with requested with specified compression while <b>--add-compression</b> makes sure than each instance has it variant added to manifest list without modifying the original instance.</p>

<p><b>--all</b></p>

<p>Push the images mentioned in the manifest list or image index, in addition to the list or index itself. (Default true)</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json, which is set using <b>buildah login</b>. If the authorization state is not found there, $HOME/.docker/config.json is checked, which is set using <b>docker login</b>.</p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--compression-format</b> <i>format</i></p>

<p>Specifies the compression format to use. Supported values are: <b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>.</p>

<p><b>--compression-level</b> <i>level</i></p>

<p>Specify the compression level used with the compression.</p>

<p>Specifies the compression level to use. The value is specific to the compression algorithm used, e.g. for zstd the accepted values are in the range 1-20 (inclusive), while for gzip it is 1-9 (inclusive).</p>

<p><b>--creds</b> <i>creds</i></p>

<p>The [username[:password]] to use to authenticate with the registry if required. If one or both values are not supplied, a command line prompt will appear and the value can be entered. The password is entered without echo.</p>

<p><b>--digestfile</b> <i>Digestfile</i></p>

<p>After copying the image, write the digest of the resulting image to the file.</p>

<p><b>--force-compression</b></p>

<p>If set, push uses the specified compression algorithm even if the destination contains a differently-compressed variant already. Defaults to <b>true</b> if <b>--compression-format</b> is explicitly specified on the command-line, <b>false</b> otherwise.</p>

<p><b>--format</b>, <b>-f</b></p>

<p>Manifest list type (oci or v2s2) to use when pushing the list (default is oci).</p>

<p><b>--quiet</b>, <b>-q</b></p>

<p>Don't output progress information when pushing lists.</p>

<p><b>--remove-signatures</b></p>

<p>Don't copy signatures when pushing images.</p>

<p><b>--retry</b> <i>attempts</i></p>

<p>Number of times to retry in case of failure when performing push of images to registry.</p>

<p>Defaults to <b>3</b>.</p>

<p><b>--retry-delay</b> <i>duration</i></p>

<p>Duration of delay between retry attempts in case of failure when performing push of images to registry.</p>

<p>Defaults to <b>2s</b>.</p>

<p><b>--rm</b></p>

<p>Delete the manifest list or image index from local storage if pushing succeeds.</p>

<p><b>--sign-by</b> <i>fingerprint</i></p>

<p>Sign the pushed images using the GPG key that matches the specified fingerprint.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>
 <h2>EXAMPLE</h2>
<pre>buildah manifest push mylist:v1.11 registry.example.org/mylist:v1.11
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-login(1), buildah-manifest(1), buildah-manifest-create(1), buildah-manifest-add(1), buildah-manifest-remove(1), buildah-manifest-annotate(1), buildah-manifest-inspect(1), buildah-rmi(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1)</p>
