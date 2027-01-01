---
title: "skopeo-sync(1)"
name: "skopeo-sync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-sync/"
description: "skopeo-sync – Synchronize images between registry repositories and local directories."
---

<p>skopeo-sync – Synchronize images between registry repositories and local directories.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo sync [options] --src transport --dest transport source destination</code></pre><h2>DESCRIPTION</h2>
<p>Synchronize images between registry repositories and local directories. Synchronization is achieved by copying all the images found at <i>source</i> to <i>destination</i> - useful when synchronizing a local container registry mirror or for populating registries running inside of air-gapped environments.</p>

<p>Differently from other skopeo commands, skopeo sync requires both source and destination transports to be specified separately from <i>source</i> and <i>destination</i>. One of the problems of prefixing a destination with its transport is that, the registry <b>docker://hostname:port</b> would be wrongly interpreted as an image reference at a non-fully qualified registry, with <b>hostname</b> and <b>port</b> the image name and tag.</p>

<p>Available <i>source</i> transports: <br/> - <i>docker</i> (i.e. <b>--src docker</b>): <i>source</i> is a repository hosted on a container registry (e.g.: <b>registry.example.com/busybox</b>). <br/> If no image tag is specified, skopeo sync copies all the tags found in that repository. <br/> - <i>dir</i> (i.e. <b>--src dir</b>): <i>source</i> is a local directory path (e.g.: <b>/media/usb/</b>). Refer to <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) <b>dir:</b><i>path</i> for the local image format. <br/> - <i>yaml</i> (i.e. <b>--src yaml</b>): <i>source</i> is local YAML file path. <br/> The YAML file should specify the list of images copied from different container registries (local directories are not supported). Refer to EXAMPLES for the file format.</p>

<p>Available <i>destination</i> transports: <br/> - <i>docker</i> (i.e. <b>--dest docker</b>): <i>destination</i> is a container registry (e.g.: <b>my-registry.local.lan</b>). <br/> - <i>dir</i> (i.e. <b>--dest dir</b>): <i>destination</i> is a local directory path (e.g.: <b>/media/usb/</b>). <br/> One directory per source 'image:tag' is created for each copied image.</p>

<p>When the <b>--scoped</b> option is specified, images are prefixed with the source image path so that multiple images with the same name can be stored at <i>destination</i>.</p>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--all</b>, <b>-a</b> If one of the images in <b>src</b> refers to a list of images, instead of copying just the image which matches the current OS and architecture (subject to the use of the global --override-os, --override-arch and --override-variant options), attempt to copy all of the images in the list, and the list itself.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the credential search mechanism and defaults on other platforms.</p>

<p>Use <b>skopeo login</b> to manage the credentials.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--src-authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file for the source registry. Uses path given by <b>--authfile</b>, if not provided.</p>

<p><b>--dest-authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file for the destination registry. Uses path given by <b>--authfile</b>, if not provided.</p>

<p><b>--dry-run</b></p>

<p>Run the sync without actually copying data to the destination.</p>

<p><b>--src</b>, <b>-s</b> <i>transport</i> Transport for the source repository.</p>

<p><b>--dest</b>, <b>-d</b> <i>transport</i> Destination transport.</p>

<p><b>--format</b>, <b>-f</b> <i>manifest-type</i> Manifest Type (oci, v2s1, or v2s2) to use when syncing image(s) to a destination (default is manifest type of source, with fallbacks).</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement.</p>

<p><b>--scoped</b> Prefix images with the source image path, so that multiple images with the same name can be stored at <i>destination</i>.</p>

<p><b>--append-suffix</b> <i>tag-suffix</i> String to append to destination tags.</p>

<p><b>--digestfile</b> <i>path</i></p>

<p>After copying the images from source, write the digest of the resulting images along with Image Reference.</p>

<pre>sha256:bf91f90823248017a4f920fb541727fa8368dc6cf377a7debbd271cf6a31c8a7 docker://myhost.com/alpine:edge
sha256:31603596830fc7e56753139f9c2c6bd3759e48a850659506ebfb885d1cf3aef5 docker://myhost.com/postgres:14.3
</pre>

<p><b>--preserve-digests</b></p>

<p>Preserve the digests during copying. Fail if the digest cannot be preserved.</p>

<p>This option does not change what will be copied; consider using <b>--all</b> at the same time.</p>

<p><b>--remove-signatures</b> Do not copy signatures, if any, from <i>source-image</i>. This is necessary when copying a signed image to a destination which does not support signatures.</p>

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

<p><b>--src-creds</b> <i>username[:password]</i> for accessing the source registry.</p>

<p><b>--dest-creds</b> <i>username[:password]</i> for accessing the destination registry.</p>

<p><b>--src-cert-dir</b> <i>path</i> Use certificates (*.crt, *.cert, *.key) at <i>path</i> to connect to the source registry or daemon.</p>

<p><b>--src-no-creds</b> Access the registry anonymously.</p>

<p><b>--src-tls-verify</b>=<i>bool</i> Require HTTPS and verify certificates when talking to a container source registry or daemon. Default to source registry entry in registry.conf setting.</p>

<p><b>--dest-cert-dir</b> <i>path</i> Use certificates (*.crt, *.cert, *.key) at <i>path</i> to connect to the destination registry or daemon.</p>

<p><b>--dest-no-creds</b> Access the registry anonymously.</p>

<p><b>--dest-tls-verify</b>=<i>bool</i> Require HTTPS and verify certificates when talking to a container destination registry or daemon. Default to destination registry entry in registry.conf setting.</p>

<p><b>--src-registry-token</b> <i>Bearer token</i> for accessing the source registry.</p>

<p><b>--dest-registry-token</b> <i>Bearer token</i> for accessing the destination registry.</p>

<p><b>--retry-times</b></p>

<p>The number of times to retry. By default, no retries are attempted.</p>

<p><b>--retry-delay</b></p>

<p>Fixed delay between retries. If not set (or set to 0s), retry wait time will be exponentially increased based on the number of failed attempts.</p>

<p><b>--keep-going</b> If any errors occur during copying of images, those errors are logged and the process continues syncing rest of the images and finally fails at the end.</p>

<p><b>--src-username</b></p>

<p>The username to access the source registry.</p>

<p><b>--src-password</b></p>

<p>The password to access the source registry.</p>

<p><b>--dest-username</b></p>

<p>The username to access the destination registry.</p>

<p><b>--dest-password</b></p>

<p>The password to access the destination registry.</p>
 <h2>EXAMPLES</h2> <h3>Synchronizing to a local directory</h3>
<pre>$ skopeo sync --src docker --dest dir registry.example.com/busybox /media/usb
</pre>

<p>Images are located at:</p>

<pre>/media/usb/busybox:1-glibc
/media/usb/busybox:1-musl
/media/usb/busybox:1-ubuntu
...
/media/usb/busybox:latest
</pre>
 <h3>Synchronizing to a container registry from local</h3>
<p>Images are located at:</p>

<pre>/media/usb/busybox:1-glibc
</pre>

<p>Sync run</p>

<pre>$ skopeo sync --src dir --dest docker /media/usb/busybox:1-glibc my-registry.local.lan/test/
</pre>

<p>Destination registry content:</p>

<pre>REPO                                 TAGS
my-registry.local.lan/test/busybox   1-glibc
</pre>
 <h3>Synchronizing to a local directory, scoped</h3>
<pre>$ skopeo sync --src docker --dest dir --scoped registry.example.com/busybox /media/usb
</pre>

<p>Images are located at:</p>

<pre>/media/usb/registry.example.com/busybox:1-glibc
/media/usb/registry.example.com/busybox:1-musl
/media/usb/registry.example.com/busybox:1-ubuntu
...
/media/usb/registry.example.com/busybox:latest
</pre>
 <h3>Synchronizing to a container registry</h3>
<pre>$ skopeo sync --src docker --dest docker registry.example.com/busybox my-registry.local.lan
</pre>

<p>Destination registry content:</p>

<pre>REPO                         TAGS
registry.local.lan/busybox   1-glibc, 1-musl, 1-ubuntu, ..., latest
</pre>
 <h3>Synchronizing to a container registry keeping the repository</h3>
<pre>$ skopeo sync --src docker --dest docker registry.example.com/repo/busybox my-registry.local.lan/repo
</pre>

<p>Destination registry content:</p>

<pre>REPO                              TAGS
registry.local.lan/repo/busybox   1-glibc, 1-musl, 1-ubuntu, ..., latest
</pre>
 <h3>Synchronizing to a container registry with tag suffix</h3>
<pre>$ skopeo sync --src docker --dest docker --append-suffix '-mirror' registry.example.com/busybox my-registry.local.lan
</pre>

<p>Destination registry content:</p>

<pre>REPO                         TAGS
registry.local.lan/busybox   1-glibc-mirror, 1-musl-mirror, 1-ubuntu-mirror, ..., latest-mirror
</pre>
 <h3>YAML file content (used <i>source</i> for <b>**--src</b> <b>yaml**</b>)</h3>
<pre>registry.example.com:
    images:
        busybox: []
        redis:
            - &quot;1.0&quot;
            - &quot;2.0&quot;
            - &quot;sha256:0000000000000000000000000000000011111111111111111111111111111111&quot;
    images-by-tag-regex:
        nginx: ^1\.13\.[12]-alpine-perl$
    images-by-semver:
        alpine: &quot;&gt;= 3.12.0&quot;
    credentials:
        username: john
        password: this is a secret
    tls-verify: true
    cert-dir: /home/john/certs
quay.io:
    tls-verify: false
    images:
        coreos/etcd:
            - latest
</pre>

<p>If the yaml filename is <b>sync.yml</b>, sync run:</p>

<pre>$ skopeo sync --src yaml --dest docker sync.yml my-registry.local.lan/repo/
</pre>

<p>This will copy the following images: - Repository <b>registry.example.com/busybox</b>: all images, as no tags are specified. - Repository <b>registry.example.com/redis</b>: images tagged &quot;1.0&quot; and &quot;2.0&quot; along with image with digest &quot;sha256:0000000000000000000000000000000011111111111111111111111111111111&quot;. - Repository <b>registry.example.com/nginx</b>: images tagged &quot;1.13.1-alpine-perl&quot; and &quot;1.13.2-alpine-perl&quot;. - Repository <b>quay.io/coreos/etcd</b>: images tagged &quot;latest&quot;. - Repository <b>registry.example.com/alpine</b>: all images with tags match the semantic version constraint &quot;&gt;= 3.12.0&quot; (&quot;3.12.0, &quot;3.12.1&quot;, ... ,&quot;4.0.0&quot;, ...)</p>

<p>The full list of possible semantic version comparisons can be found in the upstream library's documentation: https://github.com/Masterminds/semver/tree/v3.2.0#basic-comparisons.</p>

<p>Version ordering and precedence is understood as defined here: https://semver.org/#spec-item-11.</p>

<p>For the registry <b>registry.example.com</b>, the &quot;john&quot;/&quot;this is a secret&quot; credentials are used, with server TLS certificates located at <b>/home/john/certs</b>.</p>

<p>TLS verification is normally enabled, and it can be disabled setting <b>tls-verify</b> to <b>false</b>. In the above example, TLS verification is enabled for <b>registry.example.com</b>, while is disabled for <b>quay.io</b>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5), <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Flavio Castelli fcastelli@suse.com ⟨mailto:fcastelli@suse.com⟩, Marco Vedovati mvedovati@suse.com ⟨mailto:mvedovati@suse.com⟩</p>
