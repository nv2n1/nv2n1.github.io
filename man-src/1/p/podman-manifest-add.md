---
title: "podman-manifest-add(1)"
name: "podman-manifest-add"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-add/"
description: "podman-manifest-add – Add an image or artifact to a manifest list or image index"
---

<p>podman-manifest-add – Add an image or artifact to a manifest list or image index</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest add [options] listnameorindexname [transport]:imagename imageorartifactname [...]</code></pre><h2>DESCRIPTION</h2>
<p>Adds the specified image to the specified manifest list or image index, or creates an artifact manifest and adds it to the specified image index.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b></h3>
<p>If the image which is added to the list or index is itself a list or index, add all of the contents to the local list. By default, only one image from such a list or index is added to the list or index. Combining <i>--all</i> with any of the other options described below is NOT recommended.</p>
 <h3><b>--annotation</b>=<i>annotation=value</i></h3>
<p>Set an annotation on the entry for the specified image or artifact.</p>
 <h3><b>--arch</b>=<i>architecture</i></h3>
<p>Override the architecture which the list or index records as a requirement for the image. If <i>imageName</i> refers to a manifest list or image index, the architecture information is retrieved from it. Otherwise, it is retrieved from the image's configuration information.</p>
 <h3><b>--artifact</b></h3>
<p>Create an artifact manifest and add it to the image index. Arguments after the index name will be interpreted as file names rather than as image references. In most scenarios, the <b>--artifact-type</b> option should also be specified.</p>
 <h3><b>--artifact-config</b>=<i>path</i></h3>
<p>When creating an artifact manifest and adding it to the image index, use the specified file's contents as the configuration blob in the artifact manifest. In most scenarios, leaving the default value, which signifies an empty configuration, unchanged, is the preferred option.</p>
 <h3><b>--artifact-config-type</b>=<i>type</i></h3>
<p>When creating an artifact manifest and adding it to the image index, use the specified MIME type as the <b>mediaType</b> associated with the configuration blob in the artifact manifest. In most scenarios, leaving the default value, which signifies either an empty configuration or the standard OCI configuration type, unchanged, is the preferred option.</p>
 <h3><b>--artifact-exclude-titles</b></h3>
<p>When creating an artifact manifest and adding it to the image index, do not set &quot;org.opencontainers.image.title&quot; annotations equal to the file's basename for each file added to the artifact manifest. Tools which retrieve artifacts from a registry may use these values to choose names for files when saving artifacts to disk, so this option is not recommended unless it is required for interoperability with a particular registry.</p>
 <h3><b>--artifact-layer-type</b>=<i>type</i></h3>
<p>When creating an artifact manifest and adding it to the image index, use the specified MIME type as the <b>mediaType</b> associated with the files' contents. If not specified, guesses based on either the files names or their contents will be made and used, but the option should be specified if certainty is needed.</p>
 <h3><b>--artifact-subject</b>=<i>imageName</i></h3>
<p>When creating an artifact manifest and adding it to the image index, set the <i>subject</i> field in the artifact manifest to mark the artifact manifest as being associated with the specified image in some way. An artifact manifest can only be associated with, at most, one subject.</p>
 <h3><b>--artifact-type</b>=<i>type</i></h3>
<p>When creating an artifact manifest, use the specified MIME type as the manifest's <b>artifactType</b> value instead of the less informative default value.</p>
 <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--features</b>=<i>feature</i></h3>
<p>Specify the features list which the list or index records as requirements for the image. This option is rarely used.</p>
 <h3><b>--os</b>=<i>OS</i></h3>
<p>Override the OS which the list or index records as a requirement for the image. If <i>imagename</i> refers to a manifest list or image index, the OS information is retrieved from it. Otherwise, it is retrieved from the image's configuration information.</p>
 <h3><b>--os-version</b>=<i>version</i></h3>
<p>Specify the OS version which the list or index records as a requirement for the image. This option is rarely used.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h3><b>--variant</b></h3>
<p>Specify the variant which the list or index records for the image. This option is typically used to distinguish between multiple entries which share the same architecture value, but which expect different versions of its instruction set.</p>
 <h2>Transport</h2>
<p>Multiple transports are supported:</p>

<p><b>docker://</b><i>docker-reference</i> <i>(default)</i> <br/> An image in a registry implementing the &quot;Docker Registry HTTP API V2&quot;. By default, uses the authorization state in <b>$XDG_RUNTIME_DIR/containers/auth.json</b>, which is set using <b>(podman login)</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>(docker login)</b>.</p>

<pre>$ podman manifest add mylist:v1.11 docker://quay.io/username/myimage
</pre>

<p><b>containers-storage:</b><i>oci-reference</i> <br/> An image in <i>oci-reference</i> format stored in the local container storage. <i>oci-reference</i> must contain a tag.</p>

<pre>$ podman manifest add mylist:v1.11 containers-storage:quay.io/username/myimage
</pre>

<p><b>dir:</b><i>path</i> <br/> An existing local directory <i>path</i> storing the manifest, layer tarballs, and signatures as individual files. This <br/> is a non-standardized format, primarily useful for debugging or noninvasive container inspection.</p>

<pre>$ podman manifest add dir:/tmp/myimage
</pre>

<p><b>docker-archive:</b><i>path</i>[<b>:</b><i>docker-reference</i>] <br/> An image is stored in the <b>docker save</b> formatted file. <i>docker-reference</i> is only used when creating such a <br/> file, and it must not contain a digest.</p>

<pre>$ podman manifest add docker-archive:/tmp/myimage
</pre>

<p><b>docker-daemon:</b><i>docker-reference</i> <br/> An image in <i>docker-reference</i> format stored in the docker daemon internal storage. The <i>docker-reference</i> can also be an image ID (docker-daemon:algo:digest).</p>

<pre>$ sudo podman manifest add docker-daemon:docker.io/library/myimage:33
</pre>

<p><b>oci-archive:</b><i>path</i><b>:</b><i>tag</i> <br/> An image <i>tag</i> in a directory compliant with &quot;Open Container Image Layout Specification&quot; at <i>path</i>.</p>

<pre>$ podman manifest add oci-archive:/tmp/myimage
</pre>
 <h2>EXAMPLES</h2>
<p>Add specified default image from source manifest list to destination manifest list:</p>

<pre>podman manifest add mylist:v1.11 docker://fedora
71c201d10fffdcac52968a000d85a0a016ca1c7d5473948000d3131c1773d965
</pre>

<p>Add all images from source manifest list to destination manifest list:</p>

<pre>podman manifest add --all mylist:v1.11 docker://fedora
71c201d10fffdcac52968a000d85a0a016ca1c7d5473948000d3131c1773d965
</pre>

<p>Add selected image matching arch and variant from source manifest list to destination manifest list:</p>

<pre>podman manifest add --arch arm64 --variant v8 mylist:v1.11 docker://71c201d10fffdcac52968a000d85a0a016ca1c7d5473948000d3131c1773d965
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b></p>
