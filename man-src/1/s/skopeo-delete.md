---
title: "skopeo-delete(1)"
name: "skopeo-delete"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-delete/"
description: "skopeo-delete – Mark the image-name for later deletion by the registry's garbage collector."
---

<p>skopeo-delete – Mark the <i>image-name</i> for later deletion by the registry's garbage collector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo delete [options] image-name</code></pre><h2>DESCRIPTION</h2>
<p>Mark <i>image-name</i> for deletion. The effect of this is registry-specific; many registries don’t support this operation, or don’t allow it in some circumstances / configurations.</p>

<p><b>WARNING</b>: If <i>image-name</i> contains a digest, this affects the referenced manifest, and may delete all tags (within the current repository?) pointing to that manifest.</p>

<p><b>WARNING</b>: If <i>image-name</i> contains a tag (but not a digest), in the current version of Skopeo this resolves the tag into a digest, and then deletes the manifest by digest, as described above (possibly deleting all tags pointing to that manifest, not just the provided tag). This behavior may change in the future.</p>

<p>When using the github.com/distribution/distribution registry server: To release the allocated disk space, you must login to the container registry server and execute the container registry garbage collector. E.g.,</p>

<pre>/usr/bin/registry garbage-collect /etc/docker-distribution/registry/config.yml
</pre>

<p>Note: sometimes the config.yml is stored in /etc/docker/registry/config.yml</p>

<p>If you are running the container registry inside of a container you would execute something like:</p>

<pre>$ docker exec -it registry /usr/bin/registry garbage-collect /etc/docker-distribution/registry/config.yml
</pre>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the credential search mechanism and defaults on other platforms.</p>

<p>Use <b>skopeo login</b> to manage the credentials.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--creds</b> <i>username[:password]</i></p>

<p>Credentials for accessing the registry.</p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry.</p>

<p><b>--daemon-host</b> <i>host</i></p>

<p>Use docker daemon host at <i>host</i> (<b>docker-daemon:</b> transport only)</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--no-creds</b></p>

<p>Access the registry anonymously.</p>

<p>Additionally, the registry must allow deletions by setting <b>REGISTRY_STORAGE_DELETE_ENABLED=true</b> for the registry daemon.</p>

<p><b>--registry-token</b> <i>token</i></p>

<p>Bearer token for accessing the registry.</p>

<p><b>--retry-times</b></p>

<p>The number of times to retry. By default, no retries are attempted.</p>

<p><b>--retry-delay</b></p>

<p>Fixed delay between retries. If not set (or set to 0s), retry wait time will be exponentially increased based on the number of failed attempts.</p>

<p><b>--shared-blob-dir</b> <i>directory</i></p>

<p>Directory to use to share blobs across OCI repositories.</p>

<p><b>--tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to the container registry or daemon. Default to registry.conf setting.</p>

<p><b>--username</b></p>

<p>The username to access the registry.</p>

<p><b>--password</b></p>

<p>The password to access the registry.</p>
 <h2>EXAMPLES</h2>
<p>Mark image example/pause for deletion from the registry.example.com registry:</p>

<pre>$ skopeo delete docker://registry.example.com/example/pause:latest
</pre>

<p>See above for additional details on using the command <b>delete</b>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Antonio Murdaca runcom@redhat.com ⟨mailto:runcom@redhat.com⟩, Miloslav Trmac mitr@redhat.com ⟨mailto:mitr@redhat.com⟩, Jhon Honce jhonce@redhat.com ⟨mailto:jhonce@redhat.com⟩</p>
