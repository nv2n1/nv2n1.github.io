---
title: "containers-transports(5)"
name: "containers-transports"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-transports/"
description: "containers-transports – description of supported transports for copying and storing container images"
---

<p>Valentin Rothberg April 2019</p><h2>NAME</h2>
<p>containers-transports - description of supported transports for copying and storing container images</p>
 <h2>DESCRIPTION</h2>
<p>Tools which use the containers/image library, including <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), buildah(1), podman(1), all share a common syntax for referring to container images in various locations. The general form of the syntax is <i>transport</i><b>:</b><i>details</i>, where details are dependent on the specified transport, which are documented below.</p>

<p>The semantics of the image names ultimately depend on the environment where they are evaluated. For example: if evaluated on a remote server, image names might refer to paths on that server; relative paths are relative to the current directory of the image consumer.</p>
 <h3><b>containers-storage:</b>[<b>[</b><i>storage-specifier</i><b>]</b>]{<i>image-id</i>|<i>docker-reference</i>[<b>@</b><i>image-id</i>]}</h3>
<p>An image located in a local containers storage. The format of <i>docker-reference</i> is described in detail in the <b>docker</b> transport.</p>

<p>The <i>storage-specifier</i> allows for referencing storage locations on the file system and has the format <b>[</b>[<i>driver</i><b>@</b>]<i>root</i>[<b>+</b><i>run-root</i>][<b>:</b><i>options</i>]<b>]</b> where the optional <i>driver</i> refers to the storage driver (e.g., <b>overlay</b> or <b>btrfs</b>) and where <i>root</i> is an absolute path to the storage's root directory. The optional <i>run-root</i> can be used to specify the run directory of the storage where all temporary writable content is stored. The optional <i>options</i> are a comma-separated list of driver-specific options. Please refer to containers-storage.conf(5) for further information on the drivers and supported options.</p>
 <h3><b>dir:</b><i>path</i></h3>
<p>An existing local directory <i>path</i> storing the manifest, layer tarballs and signatures as individual files. This is a non-standardized format, primarily useful for debugging or noninvasive container inspection.</p>
 <h3><b>docker://</b><i>docker-reference</i></h3>
<p>An image in a registry implementing the &quot;Docker Registry HTTP API V2&quot;. By default, uses the authorization state in <b>$XDG_RUNTIME_DIR/containers/auth.json</b>, which is set using podman-login(1). If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1). The containers-registries.conf(5) further allows for configuring various settings of a registry.</p>

<p>Note that a <i>docker-reference</i> has the following format: <i>name</i>[<b>:</b><i>tag</i> | <b>@</b><i>digest</i>]. While the docker transport does not support both a tag and a digest at the same time some formats like containers-storage do. Digests can also be used in an image destination as long as the manifest matches the provided digest.</p>

<p>The docker transport supports pushing images without a tag or digest to a registry when the image name is suffixed with <b>@@unknown-digest@@</b>. The <i>name</i><b>@@unknown-digest@@</b> reference format cannot be used with a reference that has a tag or digest. The digest of images can be explored with skopeo-inspect(1).</p>

<p>If <i>name</i> does not contain a slash, it is treated as <b>docker.io/library/</b><i>name</i>. Otherwise, the component before the first slash is checked if it is recognized as a <i>hostname</i> ⟨i.e., it contains either a `.` or a `:`, or the component is exactly `localhost`⟩. If the first component of name is not recognized as a <i>hostname</i>[<b>:</b><i>port</i>], <i>name</i> is treated as <b>docker.io/</b><i>name</i>.</p>
 <h3><b>docker-archive:</b><i>path</i>[<b>:</b>{<i>docker-reference</i>|<b>@</b><i>source-index</i>}]</h3>
<p>An image is stored in the <a href="/docs/linux/man/1-docker-save/">docker-save</a>(1) formatted file.</p>

<p>Unless a tool explicitly documents otherwise, a write to a <b>docker-archive:</b> destination completely overwrites <i>path</i>, replacing it with the single provided image.</p>

<p>The <i>path</i> can refer to a stream, e.g. <b>docker-archive:/dev/stdin</b>.</p>

<p><i>docker-reference</i> must not contain a digest. Alternatively, for reading archives, <b>@</b><i>source-index</i> is a zero-based index in archive manifest (to access untagged images). If neither <i>docker-reference</i> nor <b>@</b>_source_index is specified when reading an archive, the archive must contain exactly one image.</p>
 <h3><b>docker-daemon:</b><i>docker-reference</i>|<i>algo</i><b>:</b><i>digest</i></h3>
<p>An image stored in the docker daemon's internal storage. The image must be specified as a <i>docker-reference</i> or in an alternative <i>algo</i><b>:</b><i>digest</i> format when being used as an image source. The <i>algo</i><b>:</b><i>digest</i> refers to the image ID reported by <a href="/docs/linux/man/1-docker-inspect/">docker-inspect</a>(1).</p>
 <h3><b>oci:</b><i>path</i>[<b>:</b>{<i>reference</i>|<b>@</b><i>source-index</i>}]</h3>
<p>An image in a directory structure compliant with the &quot;Open Container Image Layout Specification&quot; at <i>path</i>.</p>

<p>The <i>path</i> value terminates at the first <b>:</b> character; any further <b>:</b> characters are not separators, but a part of <i>reference</i>. The <i>reference</i> is used to set, or match, the <b>org.opencontainers.image.ref.name</b> annotation in the top-level index. For reading images, @<i>source-index</i> is a zero-based index in manifest (to access untagged images). If neither reference nor @_source_index is specified when reading an image, the path must contain exactly one image.</p>
 <h3><b>oci-archive:</b><i>path</i>[<b>:</b><i>reference</i>]</h3>
<p>An image in a <a href="/docs/linux/man/1-tar/">tar</a>(1) archive with contents compliant with the &quot;Open Container Image Layout Specification&quot; at <i>path</i>.</p>

<p>Unless a tool explicitly documents otherwise, a write to an <b>oci-archive:</b> destination completely overwrites <i>path</i>, replacing it with the single provided image.</p>

<p>The <i>path</i> value terminates at the first <b>:</b> character; any further <b>:</b> characters are not separators, but a part of <i>reference</i>. The <i>reference</i> is used to set, or match, the <b>org.opencontainers.image.ref.name</b> annotation in the top-level index. If <i>reference</i> is not specified when reading an archive, the archive must contain exactly one image.</p>
 <h3><b>sif:</b><i>path</i></h3>
<p>An image using the Singularity image format at <i>path</i>.</p>

<p>Only reading images is supported, and not all scripts can be represented in the OCI format.</p>
 <h2>Examples</h2>
<p>The following examples demonstrate how some of the containers transports can be used. The examples use skopeo-copy(1) for copying container images.</p>

<p><b>Copying an image from one registry to another</b>:</p>

<pre>$ skopeo copy docker://docker.io/library/alpine:latest docker://localhost:5000/alpine:latest
</pre>

<p><b>Copying an image from a running Docker daemon to a directory in the OCI layout</b>:</p>

<pre>$ mkdir alpine-oci
$ skopeo copy docker-daemon:alpine:latest oci:alpine-oci
$ tree alpine-oci
test-oci/
├── blobs
│   └── sha256
│       ├── 83ef92b73cf4595aa7fe214ec6747228283d585f373d8f6bc08d66bebab531b7
│       ├── 9a6259e911dcd0a53535a25a9760ad8f2eded3528e0ad5604c4488624795cecc
│       └── ff8df268d29ccbe81cdf0a173076dcfbbea4bb2b6df1dd26766a73cb7b4ae6f7
├── index.json
└── oci-layout
2 directories, 5 files
</pre>

<p><b>Copying an image from a registry to the local storage</b>:</p>

<pre>$ skopeo copy docker://docker.io/library/alpine:latest containers-storage:alpine:latest
</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/1-docker-save/">docker-save</a>(1), podman-login(1), skopeo-copy(1), skopeo-inspect(1), <a href="/docs/linux/man/1-tar/">tar</a>(1), container-registries.conf(5), containers-storage.conf(5)</p>
 <h2>AUTHORS</h2>
<p>Miloslav Trmač mitr@redhat.com ⟨mailto:mitr@redhat.com⟩ Valentin Rothberg rothberg@redhat.com ⟨mailto:rothberg@redhat.com⟩</p>
