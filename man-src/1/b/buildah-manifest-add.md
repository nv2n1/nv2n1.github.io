---
title: "buildah-manifest-add(1)"
name: "buildah-manifest-add"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-add/"
description: "buildah-manifest-add – Add an image or artifact to a manifest list or image index."
---

<p>buildah-manifest-add – Add an image or artifact to a manifest list or image index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest add [options...] listNameOrIndexName imageOrArtifactName [...]</code></pre><h2>DESCRIPTION</h2>
<p>Adds the specified image to the specified manifest list or image index, or creates an artifact manifest and adds it to the specified image index.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID and the digest of the image's manifest.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b></p>

<p>If the image which should be added to the list or index is itself a list or index, add all of the contents to the local list. By default, only one image from such a list or index will be added to the list or index. Combining <i>--all</i> with any of the other options described below is NOT recommended.</p>

<p><b>--annotation</b> <i>annotation=value</i></p>

<p>Set an annotation on the entry for the newly-added image or artifact manifest.</p>

<p><b>--arch</b></p>

<p>Override the architecture which the list or index records as a requirement for the image. If <i>imageName</i> refers to a manifest list or image index, the architecture information will be retrieved from it. Otherwise, it will be retrieved from the image's configuration information.</p>

<p><b>--artifact</b></p>

<p>Create an artifact manifest and add it to the image index. Arguments after the index name will be interpreted as file names rather than as image references. In most scenarios, the <b>--artifact-type</b> option should also be specified.</p>

<p><b>--artifact-annotation</b> <i>annotation=value</i></p>

<p>When creating an artifact manifest and adding it to the image index, set an annotation in the artifact manifest.</p>

<p><b>--artifact-config</b> <i>filename</i></p>

<p>When creating an artifact manifest and adding it to the image index, use the specified file's contents as the configuration blob in the artifact manifest. In most scenarios, leaving the default value, which signifies an empty configuration, unchanged, is the preferred option.</p>

<p><b>--artifact-config-type</b> <i>type</i></p>

<p>When creating an artifact manifest and adding it to the image index, use the specified MIME type as the <b>mediaType</b> associated with the configuration blob in the artifact manifest. In most scenarios, leaving the default value, which signifies either an empty configuration or the standard OCI configuration type, unchanged, is the preferred option.</p>

<p><b>--artifact-exclude-titles</b></p>

<p>When creating an artifact manifest and adding it to the image index, do not set &quot;org.opencontainers.image.title&quot; annotations equal to the file's basename for each file added to the artifact manifest. Tools which retrieve artifacts from a registry may use these values to choose names for files when saving artifacts to disk, so this option is not recommended unless it is required for interoperability with a particular registry.</p>

<p><b>--artifact-layer-type</b> <i>type</i></p>

<p>When creating an artifact manifest and adding it to the image index, use the specified MIME type as the <b>mediaType</b> associated with the files' contents. If not specified, guesses based on either the files names or their contents will be made and used, but the option should be specified if certainty is needed.</p>

<p><b>--artifact-subject</b> <i>imageName</i></p>

<p>When creating an artifact manifest and adding it to the image index, set the <i>subject</i> field in the artifact manifest to mark the artifact manifest as being associated with the specified image in some way. An artifact manifest can only be associated with, at most, one subject.</p>

<p><b>--artifact-type</b> <i>type</i></p>

<p>When creating an artifact manifest, use the specified MIME type as the manifest's <b>artifactType</b> value instead of the less informative default value.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information. This file is created using <b>buildah login</b>.</p>

<p>If the authorization state is not found there, $HOME/.docker/config.json is checked, which is set using <b>docker login</b>.</p>

<p>Note: You can also override the default path of the authentication file by setting the REGISTRY_AUTH_FILE environment variable. <b>export REGISTRY_AUTH_FILE=path</b></p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--creds</b> <i>creds</i></p>

<p>The [username[:password]] to use to authenticate with the registry if required. If one or both values are not supplied, a command line prompt will appear and the value can be entered. The password is entered without echo.</p>

<p><b>--features</b></p>

<p>Specify the features list which the list or index records as requirements for the image. This option is rarely used.</p>

<p><b>--os</b></p>

<p>Override the OS which the list or index records as a requirement for the image. If <i>imageName</i> refers to a manifest list or image index, the OS information will be retrieved from it. Otherwise, it will be retrieved from the image's configuration information.</p>

<p><b>--os-features</b></p>

<p>Specify the OS features list which the list or index records as requirements for the image. This option is rarely used.</p>

<p><b>--os-version</b></p>

<p>Specify the OS version which the list or index records as a requirement for the image. This option is rarely used.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>

<p><b>--variant</b></p>

<p>Specify the variant which the list or index records for the image. This option is typically used to distinguish between multiple entries which share the same architecture value, but which expect different versions of its instruction set.</p>
 <h2>EXAMPLE</h2>
<pre>buildah manifest add mylist:v1.11 docker://fedora
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:f81f09918379d5442d20dff82a298f29698197035e737f76e511d5af422cabd7
</pre>

<pre>buildah manifest add --all mylist:v1.11 docker://fedora
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:f81f09918379d5442d20dff82a298f29698197035e737f76e511d5af422cabd7
</pre>

<pre>buildah manifest add --arch arm64 --variant v8 mylist:v1.11 docker://fedora@sha256:c829b1810d2dbb456e74a695fd3847530c8319e5a95dca623e9f1b1b89020d8b
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:c829b1810d2dbb456e74a695fd3847530c8319e5a95dca623e9f1b1b89020d8b
</pre>

<pre>buildah manifest add --artifact --artifact-type application/x-cd-image mylist:v1.11 ./imagefile.iso
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:1768fae728f6f8ff3d0f8c7df409d7f4f0ca5c89b070810bd4aa4a2ed2eca8bb
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-login(1), buildah-manifest(1), buildah-manifest-create(1), buildah-manifest-remove(1), buildah-manifest-annotate(1), buildah-manifest-inspect(1), buildah-manifest-push(1), buildah-rmi(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>
