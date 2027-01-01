---

title: "skopeo(1)"
name: "skopeo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo/"
description: "skopeo – Command line utility used to interact with local and remote container images and container image registries"
---

<p>Jhon Honce August 2016</p><h2>NAME</h2>
<p>skopeo -- Command line utility used to interact with local and remote container images and container image registries</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo [global options] command [command options]</code></pre><h2>DESCRIPTION</h2>
<p><b>skopeo</b> is a command line utility providing various operations with container images and container image registries.</p>

<p><b>skopeo</b> can copy container images between various containers image stores, converting them as necessary. For example you can use <b>skopeo</b> to copy container images from one container registry to another.</p>

<p><b>skopeo</b> can convert a Docker schema 2 or schema 1 container image to an OCI image.</p>

<p><b>skopeo</b> can inspect a repository on a container registry without needlessly pulling the image. Pulling an image from a repository, especially a remote repository, is an expensive network and storage operation. Skopeo fetches the repository's manifest and displays a <b>docker inspect</b>-like json output about the repository or a tag. <b>skopeo</b>, in contrast to <b>docker inspect</b>, helps you gather useful information about a repository or a tag without requiring you to run <b>docker pull</b> - e.g. - Which tags are available for the given repository? Which labels does the image have?</p>

<p><b>skopeo</b> can sign and verify container images.</p>

<p><b>skopeo</b> can delete container images from a remote container registry.</p>

<p>Note: <b>skopeo</b> does not require any container runtimes to be running, to do most of its functionality. It also does not require root, unless you are copying images into a container runtime storage backend, like the docker daemon or github.com/containers/storage.</p>
 <h2>IMAGE NAMES</h2>
<p>Most commands refer to container images, using a <i>transport</i><b>:</b><i>details</i> format. The following formats are supported:</p>

<p><b>containers-storage:</b><i>docker-reference</i> <br/> An image located in a local containers/storage image store. Both the location and image store are specified in /etc/containers/storage.conf. (Backend for Podman, CRI-O, Buildah and friends)</p>

<p><b>dir:</b><i>path</i> <br/> An existing local directory <i>path</i> storing the manifest, layer tarballs and signatures as individual files. This is a non-standardized format, primarily useful for debugging or noninvasive container inspection.</p>

<p><b>docker://</b><i>docker-reference</i> <br/> An image in a registry implementing the &quot;Docker Registry HTTP API V2&quot;. <br/> Credentials are typically managed using <b>(skopeo login)</b>; <br/> see <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the credential search mechanism.</p>

<p><b>docker-archive:</b><i>path</i>[<b>:</b><i>docker-reference</i>] <br/> An image is stored in the <b>docker save</b> formatted file. <i>docker-reference</i> is only used when creating such a file, and it must not contain a digest.</p>

<p><b>docker-daemon:</b><i>docker-reference</i> <br/> An image <i>docker-reference</i> stored in the docker daemon internal storage. <i>docker-reference</i> must contain either a tag or a digest. Alternatively, when reading images, the format can be docker-daemon:algo:digest (an image ID).</p>

<p><b>oci:</b><i>path</i><b>:</b><i>tag</i> <br/> An image <i>tag</i> in a directory compliant with &quot;Open Container Image Layout Specification&quot; at <i>path</i>.</p>

<p><b>oci-archive:</b><i>path</i><b>:</b><i>tag</i> <br/> An image <i>tag</i> in a tar archive compliant with &quot;Open Container Image Layout Specification&quot; at <i>path</i>.</p>

<p>See <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5) ⟨https://github.com/containers/image/blob/main/docs/containers-transports.5.md⟩ for details.</p>
 <h2>OPTIONS</h2>
<p>These options should be placed before the subcommand name. Individual subcommands have their own options.</p>

<p><b>--command-timeout</b> <i>duration</i></p>

<p>Timeout for the command execution.</p>

<p><b>--debug</b></p>

<p>enable debug output</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Show help</p>

<p><b>--insecure-policy</b></p>

<p>Adopt an insecure, permissive policy that allows anything. This obviates the need for a policy file.</p>

<p><b>--override-arch</b> <i>arch</i></p>

<p>Use <i>arch</i> instead of the architecture of the machine for choosing images.</p>

<p><b>--override-os</b> <i>os</i></p>

<p>Use <i>OS</i> instead of the running OS for choosing images.</p>

<p><b>--override-variant</b> <i>variant</i></p>

<p>Use <i>variant</i> instead of the running architecture variant for choosing images.</p>

<p><b>--policy</b> <i>path-to-policy</i></p>

<p>Path to a policy.json file to use for verifying signatures and deciding whether an image is trusted, overriding the default trust policy file.</p>

<p><b>--registries.d</b> <i>dir</i></p>

<p>Use registry configuration files in <i>dir</i> (e.g. for container signature storage), overriding the default path.</p>

<p><b>--tmpdir</b> <i>dir</i></p>

<p>Directory used to store temporary files. Defaults to /var/tmp.</p>

<p><b>--user-agent-prefix</b> <i>prefix</i></p>

<p>Prefix to add to the user agent string. The resulting user agent will be in the format &quot;<i>prefix</i> skopeo/<i>version</i>&quot;.</p>

<p><b>--version</b>, <b>-v</b></p>

<p>Print the version number</p>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Description</b></td> </tr> <tr> <td>skopeo-copy(1)</td> <td>Copy an image (manifest, filesystem layers, signatures) from one location to another.</td> </tr> <tr> <td>skopeo-delete(1)</td> <td>Mark the <i>image-name</i> for later deletion by the registry's garbage collector.</td> </tr> <tr> <td>skopeo-generate-sigstore-key(1)</td> <td>Generate a sigstore public/private key pair.</td> </tr> <tr> <td>skopeo-inspect(1)</td> <td>Return low-level information about <i>image-name</i> in a registry.</td> </tr> <tr> <td>skopeo-list-tags(1)</td> <td>List image names in a transport-specific collection of images.</td> </tr> <tr> <td>skopeo-login(1)</td> <td>Login to a container registry.</td> </tr> <tr> <td>skopeo-logout(1)</td> <td>Logout of a container registry.</td> </tr> <tr> <td>skopeo-manifest-digest(1)</td> <td>Compute a manifest digest for a manifest-file and write it to standard output.</td> </tr> <tr> <td>skopeo-standalone-sign(1)</td> <td>Debugging tool - Sign an image locally without uploading.</td> </tr> <tr> <td>skopeo-standalone-verify(1)</td> <td>Debugging tool - Verify an image signature from local files.</td> </tr> <tr> <td>skopeo-sync(1)</td> <td>Synchronize images between registry repositories and local directories.</td> </tr>
</table>
 <h2>EXIT STATUS</h2>
<p><b>skopeo</b> exits with status 0 on success, non-zero on error.</p>

<p>Details about the exit statuses:</p>

<p><b>1</b> Generic error, details can be found in the error message.</p>

<p><b>2</b> The input image cannot be found. Note that this is best effort and for remote registries the status often cannot be reliably reported.</p>
 <h2>FILES</h2>
<p><b>/etc/containers/policy.json</b> <br/> Default trust policy file, if <b>--policy</b> is not specified. <br/> The policy format is documented in <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5) ⟨https://github.com/containers/image/blob/main/docs/containers-policy.json.5.md⟩ .</p>

<p><b>/etc/containers/registries.d</b> <br/> Default directory containing registry configuration, if <b>--registries.d</b> is not specified. <br/> The contents of this directory are documented in <a href="/docs/linux/man/5-containers-registries-d/">containers-registries.d</a>(5) ⟨https://github.com/containers/image/blob/main/docs/containers-registries.d.5.md⟩.</p>
 <h2>SEE ALSO</h2>
<p>skopeo-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5), containers-storage.conf(5), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5), <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Antonio Murdaca runcom@redhat.com ⟨mailto:runcom@redhat.com⟩, Miloslav Trmac mitr@redhat.com ⟨mailto:mitr@redhat.com⟩, Jhon Honce jhonce@redhat.com ⟨mailto:jhonce@redhat.com⟩</p>
