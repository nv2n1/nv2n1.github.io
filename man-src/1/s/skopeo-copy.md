---
title: "skopeo-copy(1)"
name: "skopeo-copy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-copy/"
description: "skopeo-copy – Copy an image (manifest, filesystem layers, signatures) from one location to another."
---

<p>skopeo-copy – Copy an image (manifest, filesystem layers, signatures) from one location to another.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo copy [options] source-image destination-image</code></pre><h2>DESCRIPTION</h2>
<p>Copy an image (manifest, filesystem layers, signatures) from one location to another.</p>

<p>Uses the system's trust policy to validate images, rejects images not trusted by the policy.</p>

<p><i>source-image</i> use the &quot;image name&quot; format described above</p>

<p><i>destination-image</i> use the &quot;image name&quot; format described above</p>

<p><i>source-image</i> and <i>destination-image</i> are interpreted completely independently; e.g. the destination name does not automatically inherit any parts of the source name.</p>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--additional-tag</b>=<i>strings</i></p>

<p>Additional tags (supports docker-archive).</p>

<p><b>--all</b>, <b>-a</b></p>

<p>If <i>source-image</i> refers to a list of images, instead of copying just the image which matches the current OS and architecture (subject to the use of the global --override-os, --override-arch and --override-variant options), attempt to copy all of the images in the list, and the list itself.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the credential search mechanism and defaults on other platforms.</p>

<p>Use <b>skopeo login</b> to manage the credentials.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--src-authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file for the source registry. Uses path given by <b>--authfile</b>, if not provided.</p>

<p><b>--dest-authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file for the destination registry. Uses path given by <b>--authfile</b>, if not provided.</p>

<p><b>--dest-shared-blob-dir</b> <i>directory</i></p>

<p>Directory to use to share blobs across OCI repositories.</p>

<p><b>--digestfile</b> <i>path</i></p>

<p>After copying the image, write the digest of the resulting image to the file.</p>

<p><b>--preserve-digests</b></p>

<p>Preserve the digests during copying. Fail if the digest cannot be preserved.</p>

<p>This option does not change what will be copied; consider using <b>--all</b> at the same time.</p>

<p><b>--encrypt-layer</b> <i>ints</i></p>

<p><i>Experimental</i> the 0-indexed layer indices, with support for negative indexing (e.g. 0 is the first layer, -1 is the last layer)</p>

<p><b>--format</b>, <b>-f</b> <i>manifest-type</i></p>

<p>MANIFEST TYPE (oci, v2s1, or v2s2) to use in the destination (default is manifest type of source, with fallbacks)</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--multi-arch</b> <i>option</i></p>

<p>Control what is copied if <i>source-image</i> refers to a multi-architecture image. Default is system.</p>

<p>Options: - system: Copy only the image that matches the system architecture - all: Copy the full multi-architecture image - index-only: Copy only the index</p>

<p>The index-only option usually fails unless the referenced per-architecture images are already present in the destination, or the target registry supports sparse indexes.</p>

<p><b>--quiet</b>, <b>-q</b></p>

<p>Suppress output information when copying images.</p>

<p><b>--remove-signatures</b></p>

<p>Do not copy signatures, if any, from <i>source-image</i>. Necessary when copying a signed image to a destination which does not support signatures.</p>

<p><b>--sign-by</b> <i>key-id</i></p>

<p>Add a “simple signing” signature using that key ID for an image name corresponding to <i>destination-image</i></p>

<p><b>--sign-by-sigstore</b> <i>param-file</i></p>

<p>Add a sigstore signature based on the options in the specified containers sigstore signing parameter file, <i>param-file</i>. See <a href="/docs/linux/man/5-containers-sigstore-signing-params-yaml/">containers-sigstore-signing-params.yaml</a>(5) for details about the file format.</p>

<p><b>--sign-by-sigstore-private-key</b> <i>path</i></p>

<p>Add a sigstore signature using a private key at <i>path</i> for an image name corresponding to <i>destination-image</i></p>

<p><b>--sign-by-sq-fingerprint</b> <i>fingerprint</i></p>

<p>Add a “simple signing” signature using a Sequoia-PGP key with the specified <i>fingerprint</i>.</p>

<p><b>--sign-passphrase-file</b> <i>path</i></p>

<p>The passphrase to use when signing with <b>--sign-by</b>, <b>--sign-by-sigstore-private-key</b> or <b>--sign-by-sq-fingerprint</b>. Only the first line will be read. A passphrase stored in a file is of questionable security if other users can read this file. Do not use this option if at all avoidable.</p>

<p><b>--sign-identity</b> <i>reference</i></p>

<p>The identity to use when signing the image. The identity must be a fully specified docker reference. If the identity is not specified, the target docker reference will be used.</p>

<p><b>--src-shared-blob-dir</b> <i>directory</i></p>

<p>Directory to use to share blobs across OCI repositories.</p>

<p><b>--encryption-key</b> <i>protocol:keyfile</i></p>

<p>Specifies the encryption protocol, which can be JWE (RFC7516), PGP (RFC4880), and PKCS7 (RFC2315) and the key material required for image encryption. For instance, jwe:/path/to/key.pem or pgp:admin@example.com or pkcs7:/path/to/x509-file.</p>

<p><b>--decryption-key</b> <i>key[:passphrase]</i></p>

<p>Key to be used for decryption of images. Key can point to keys and/or certificates. Decryption will be tried with all keys. If the key is protected by a passphrase, it is required to be passed in the argument and omitted otherwise.</p>

<p><b>--src-creds</b> <i>username[:password]</i></p>

<p>Credentials for accessing the source registry.</p>

<p><b>--dest-compress</b></p>

<p>Compress tarball image layers when saving to directory using the 'dir' transport. (default is same compression type as source).</p>

<p><b>--dest-decompress</b></p>

<p>Decompress tarball image layers when saving to directory using the 'dir' transport. (default is same compression type as source).</p>

<p><b>--dest-oci-accept-uncompressed-layers</b></p>

<p>Allow uncompressed image layers when saving to an OCI image using the 'oci' transport. (default is to compress things that aren't compressed).</p>

<p><b>--dest-creds</b> <i>username[:password]</i></p>

<p>Credentials for accessing the destination registry.</p>

<p><b>--src-cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the source registry or daemon.</p>

<p><b>--src-no-creds</b></p>

<p>Access the registry anonymously.</p>

<p><b>--src-tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to container source registry or daemon. Default to source registry setting.</p>

<p><b>--dest-cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the destination registry or daemon.</p>

<p><b>--dest-no-creds</b></p>

<p>Access the registry anonymously.</p>

<p><b>--dest-tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to container destination registry or daemon. Default to destination registry setting.</p>

<p><b>--src-daemon-host</b> <i>host</i></p>

<p>Copy from docker daemon at <i>host</i>. If <i>host</i> starts with <b>tcp://</b>, HTTPS is enabled by default. To use plain HTTP, use the form <b>http://</b> (default is <b>unix:///var/run/docker.sock</b>).</p>

<p><b>--dest-daemon-host</b> <i>host</i></p>

<p>Copy to docker daemon at <i>host</i>. If <i>host</i> starts with <b>tcp://</b>, HTTPS is enabled by default. To use plain HTTP, use the form <b>http://</b> (default is <b>unix:///var/run/docker.sock</b>).</p>

<p>Existing signatures, if any, are preserved as well.</p>

<p><b>--dest-compress-format</b> <i>format</i></p>

<p>Specifies the compression format to use. Supported values are: <b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>. <b>zstd:chunked</b> is incompatible with encrypting images, and will be treated as <b>zstd</b> with a warning in that case.</p>

<p><b>--dest-compress-level</b> <i>format</i></p>

<p>Specifies the compression level to use. The value is specific to the compression algorithm used, e.g. for zstd the accepted values are in the range 1-20 (inclusive), while for gzip it is 1-9 (inclusive).</p>

<p><b>--dest-force-compress-format</b></p>

<p>Ensures that the compression algorithm set in --dest-compress-format is used exclusively.</p>

<p><b>--src-registry-token</b> <i>token</i></p>

<p>Bearer token for accessing the source registry.</p>

<p><b>--dest-registry-token</b> <i>token</i></p>

<p>Bearer token for accessing the destination registry.</p>

<p><b>--dest-precompute-digests</b></p>

<p>Precompute digests to ensure layers are not uploaded that already exist on the destination registry. Layers with initially unknown digests (ex. compressing &quot;on the fly&quot;) will be temporarily streamed to disk.</p>

<p><b>--retry-times</b></p>

<p>The number of times to retry. By default, no retries are attempted.</p>

<p><b>--retry-delay</b></p>

<p>Fixed delay between retries. If not set (or set to 0s), retry wait time will be exponentially increased based on the number of failed attempts.</p>

<p><b>--src-username</b></p>

<p>The username to access the source registry.</p>

<p><b>--src-password</b></p>

<p>The password to access the source registry.</p>

<p><b>--dest-username</b></p>

<p>The username to access the destination registry.</p>

<p><b>--dest-password</b></p>

<p>The password to access the destination registry.</p>

<p><b>--image-parallel-copies</b> <i>n</i></p>

<p>Maximum number of image layers to be copied (pulled/pushed) simultaneously. Not setting this field will fall back to containers/image defaults.</p>
 <h2>EXAMPLES</h2>
<p>To just copy an image from one registry to another:</p>

<pre>$ skopeo copy docker://quay.io/skopeo/stable:latest docker://registry.example.com/skopeo:latest
</pre>

<p>To copy the layers of the docker.io busybox image to a local directory:</p>

<pre>$ mkdir -p /var/lib/images/busybox
$ skopeo copy docker://busybox:latest dir:/var/lib/images/busybox
$ ls /var/lib/images/busybox/*
  /tmp/busybox/2b8fd9751c4c0f5dd266fcae00707e67a2545ef34f9a29354585f93dac906749.tar
  /tmp/busybox/manifest.json
  /tmp/busybox/8ddc19f16526912237dd8af81971d5e4dd0587907234be2b83e249518d5b673f.tar
</pre>

<p>To create an archive consumable by <b>docker load</b> (but note that using a registry is almost always more efficient):</p>

<pre>$ skopeo copy docker://busybox:latest docker-archive:archive-file.tar:busybox:latest
</pre>

<p>To copy and sign an image:</p>

<pre>$ skopeo copy --sign-by dev@example.com containers-storage:example/busybox:streaming docker://example/busybox:gold
</pre>

<p>To encrypt an image:</p>

<pre>$ skopeo copy docker://docker.io/library/nginx:1.17.8 oci:local_nginx:1.17.8
$ openssl genrsa -out private.key 1024
$ openssl rsa -in private.key -pubout &gt; public.key
$ skopeo copy --encryption-key jwe:./public.key oci:local_nginx:1.17.8 oci:try-encrypt:encrypted
</pre>

<p>To decrypt an image:</p>

<pre>$ skopeo copy --decryption-key ./private.key oci:try-encrypt:encrypted oci:try-decrypt:decrypted
</pre>

<p>To copy encrypted image without decryption:</p>

<pre>$ skopeo copy oci:try-encrypt:encrypted oci:try-encrypt-copy:encrypted
</pre>

<p>To decrypt an image that requires more than one key:</p>

<pre>$ skopeo copy --decryption-key ./private1.key --decryption-key ./private2.key --decryption-key ./private3.key oci:try-encrypt:encrypted oci:try-decrypt:decrypted
</pre>

<p>Container images can also be partially encrypted by specifying the index of the layer. Layers are 0-indexed indices, with support for negative indexing. i.e. 0 is the first layer, -1 is the last layer.</p>

<p>Let's say out of 3 layers that the image <b>docker.io/library/nginx:1.17.8</b> is made up of, we only want to encrypt the 2nd layer,</p>

<pre>$ skopeo copy --encryption-key jwe:./public.key --encrypt-layer 1 oci:local_nginx:1.17.8 oci:try-encrypt:encrypted
</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5), <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5), <a href="/docs/linux/man/5-containers-signature/">containers-signature</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Antonio Murdaca runcom@redhat.com ⟨mailto:runcom@redhat.com⟩, Miloslav Trmac mitr@redhat.com ⟨mailto:mitr@redhat.com⟩, Jhon Honce jhonce@redhat.com ⟨mailto:jhonce@redhat.com⟩</p>
