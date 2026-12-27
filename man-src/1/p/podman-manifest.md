---
title: "podman-manifest(1)"
name: "podman-manifest"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest/"
description: "podman-manifest – Create and manipulate manifest lists and image indexes"
---

<p>podman-manifest – Create and manipulate manifest lists and image indexes</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest subcommand</code></pre><h2>DESCRIPTION</h2>
<p>The <b>podman manifest</b> command provides subcommands which can be used to:</p>

<pre>* Create a working Docker manifest list or OCI image index.
</pre>
 <h2>SUBCOMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>add</td> <td>podman-manifest-add(1)</td> <td>Add an image or artifact to a manifest list or image index.</td> </tr> <tr> <td>annotate</td> <td>podman-manifest-annotate(1)</td> <td>Add and update information about an image or artifact in a manifest list or image index.</td> </tr> <tr> <td>create</td> <td>podman-manifest-create(1)</td> <td>Create a manifest list or image index.</td> </tr> <tr> <td>exists</td> <td>podman-manifest-exists(1)</td> <td>Check if the given manifest list exists in local storage</td> </tr> <tr> <td>inspect</td> <td>podman-manifest-inspect(1)</td> <td>Display a manifest list or image index.</td> </tr> <tr> <td>push</td> <td>podman-manifest-push(1)</td> <td>Push a manifest list or image index to a registry.</td> </tr> <tr> <td>remove</td> <td>podman-manifest-remove(1)</td> <td>Remove an item from a manifest list or image index.</td> </tr> <tr> <td>rm</td> <td>podman-manifest-rm(1)</td> <td>Remove manifest list or image index from local storage.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <h3>Building a multi-arch manifest list from a Containerfile</h3>
<p>Assuming the <b>Containerfile</b> uses <b>RUN</b> instructions, the host needs a way to execute non-native binaries. Configuring this is beyond the scope of this example. Building a multi-arch manifest list <b>shazam</b> in parallel across 4-threads can be done like this:</p>

<pre>    $ platarch=linux/amd64,linux/ppc64le,linux/arm64,linux/s390x
    $ podman build --jobs=4 --platform=$platarch --manifest shazam .
</pre>

<p><b>Note:</b> The <b>--jobs</b> argument is optional. Do not use the <b>podman build</b> command's <b>--tag</b> (or <b>-t</b>) option when building a multi-arch manifest list.</p>
 <h3>Assembling a multi-arch manifest from separately built images</h3>
<p>Assuming <b>example.com/example/shazam:$arch</b> images are built separately on other hosts and pushed to the <b>example.com</b> registry. They may be combined into a manifest list, and pushed using a simple loop:</p>

<pre>    $ REPO=example.com/example/shazam
    $ podman manifest create $REPO:latest
    $ for IMGTAG in amd64 s390x ppc64le arm64; do   
              podman manifest add $REPO:latest docker://$REPO:IMGTAG;   
          done
    $ podman manifest push --all $REPO:latest
</pre>

<p><b>Note:</b> The <b>add</b> instruction argument order is <b>&lt;manifest&gt;</b> then <b>&lt;image&gt;</b>. Also, the <b>--all</b> push option is required to ensure all contents are pushed, not just the native platform/arch.</p>
 <h3>Removing and tagging a manifest list before pushing</h3>
<p>Special care is needed when removing and pushing manifest lists, as opposed to the contents. You almost always want to use the <b>manifest rm</b> and <b>manifest push --all</b> subcommands. For example, a rename and push can be performed like this:</p>

<pre>    $ podman tag localhost/shazam example.com/example/shazam
    $ podman manifest rm localhost/shazam
    $ podman manifest push --all example.com/example/shazam
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest-add(1)</b>, <b>podman-manifest-annotate(1)</b>, <b>podman-manifest-create(1)</b>, <b>podman-manifest-inspect(1)</b>, <b>podman-manifest-push(1)</b>, <b>podman-manifest-remove(1)</b></p>
