---
title: "buildah-manifest(1)"
name: "buildah-manifest"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest/"
description: "buildah-manifest – Create and manipulate manifest lists and image indexes."
---

<p>buildah-manifest – Create and manipulate manifest lists and image indexes.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest COMMAND [OPTIONS] [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>buildah manifest</b> command provides subcommands which can be used to:</p>

<pre>* Create a working Docker manifest list or OCI image index.
* Add an entry to a manifest list or image index for a specified image.
* Add an entry to an image index for an artifact manifest referring to a file.
* Add or update information about an entry in a manifest list or image index.
* Delete a working container or an image.
* Push a manifest list or image index to a registry or other location.
</pre>
 <h2>SUBCOMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>add</td> <td>buildah-manifest-add(1)</td> <td>Add an image or artifact to a manifest list or image index.</td> </tr> <tr> <td>annotate</td> <td>buildah-manifest-annotate(1)</td> <td>Add or update information about an image or artifact in a manifest list or image index.</td> </tr> <tr> <td>create</td> <td>buildah-manifest-create(1)</td> <td>Create a manifest list or image index.</td> </tr> <tr> <td>exists</td> <td>buildah-manifest-exists(1)</td> <td>Check if a manifest list exists in local storage.</td> </tr> <tr> <td>inspect</td> <td>buildah-manifest-inspect(1)</td> <td>Display the contents of a manifest list or image index.</td> </tr> <tr> <td>push</td> <td>buildah-manifest-push(1)</td> <td>Push a manifest list or image index to a registry or other location.</td> </tr> <tr> <td>remove</td> <td>buildah-manifest-remove(1)</td> <td>Remove an image from a manifest list or image index.</td> </tr> <tr> <td>rm</td> <td>buildah-manifest-rm(1)</td> <td>Remove manifest list from local storage.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <h3>Building a multi-arch manifest list from a Containerfile</h3>
<p>Assuming the <b>Containerfile</b> uses <b>RUN</b> instructions, the host needs a way to execute non-native binaries. Configuring this is beyond the scope of this example. Building a multi-arch manifest list <b>shazam</b> in parallel across 4-threads can be done like this:</p>

<pre>    $ platarch=linux/amd64,linux/ppc64le,linux/arm64,linux/s390x
    $ buildah build --jobs=4 --platform=$platarch --manifest shazam .
</pre>

<p><b>Note:</b> The <b>--jobs</b> argument is optional, and the <b>--manifest</b> option should be used instead of the<b>-t</b> or <b>--tag</b> options.</p>
 <h3>Assembling a multi-arch manifest from separately built images</h3>
<p>Assuming <b>example.com/example/shazam:$arch</b> images are built separately on other hosts and pushed to the <b>example.com</b> registry. They may be combined into a manifest list, and pushed using a simple loop:</p>

<pre>    $ REPO=example.com/example/shazam
    $ buildah manifest create $REPO:latest
    $ for IMGTAG in amd64 s390x ppc64le arm64; do   
              buildah manifest add $REPO:latest docker://$REPO:IMGTAG;   
          done
    $ buildah manifest push --all $REPO:latest
</pre>

<p><b>Note:</b> The <b>add</b> instruction argument order is <b>&lt;manifest&gt;</b> then <b>&lt;image&gt;</b>. Also, the <b>--all</b> push option is required to ensure all contents are pushed, not just the native platform/arch.</p>
 <h3>Removing and tagging a manifest list before pushing</h3>
<p>Special care is needed when removing and pushing manifest lists, as opposed to the contents. You almost always want to use the <b>manifest rm</b> and <b>manifest push --all</b> subcommands. For example, a rename and push could be performed like this:</p>

<pre>    $ buildah tag localhost/shazam example.com/example/shazam
    $ buildah manifest rm localhost/shazam
    $ buildah manifest push --all example.com/example/shazam
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-manifest-create(1), buildah-manifest-add(1), buildah-manifest-remove(1), buildah-manifest-annotate(1), buildah-manifest-inspect(1), buildah-manifest-push(1), buildah-manifest-rm(1)</p>
