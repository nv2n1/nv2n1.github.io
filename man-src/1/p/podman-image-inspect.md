---
title: "podman-image-inspect(1)"
name: "podman-image-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-inspect/"
description: "podman-image-inspect – Display an image's configuration"
---

<p>podman-image-inspect – Display an image's configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image inspect [options] image [image ...]</code></pre><h2>DESCRIPTION</h2>
<p>This displays the low-level information on images identified by name or ID. By default, this renders all results in a JSON array. If a format is specified, the given template is executed for each result.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Format the output using the given Go template. The keys of the returned JSON can be used as the values for the --format flag (see examples below).</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Annotations ...</td> <td>Annotation information included in the image</td> </tr> <tr> <td>.Architecture</td> <td>Architecture of software in the image</td> </tr> <tr> <td>.Author</td> <td>Image author</td> </tr> <tr> <td>.Comment</td> <td>Image comment</td> </tr> <tr> <td>.Config ...</td> <td>Structure with config info</td> </tr> <tr> <td>.Created ...</td> <td>Image creation time (string, ISO3601)</td> </tr> <tr> <td>.Digest</td> <td>Image digest (sha256:+64-char hash)</td> </tr> <tr> <td>.GraphDriver ...</td> <td>Structure for the graph driver info</td> </tr> <tr> <td>.HealthCheck ...</td> <td>Structure for the health check info</td> </tr> <tr> <td>.History</td> <td>History information stored in image</td> </tr> <tr> <td>.ID</td> <td>Image ID (full 64-char hash)</td> </tr> <tr> <td>.Labels ...</td> <td>Label information included in the image</td> </tr> <tr> <td>.ManifestType</td> <td>Manifest type of the image</td> </tr> <tr> <td>.NamesHistory</td> <td>Name history information stored in image</td> </tr> <tr> <td>.Os</td> <td>Operating system of software in the image</td> </tr> <tr> <td>.Parent</td> <td>Parent image of the specified image</td> </tr> <tr> <td>.RepoDigests</td> <td>Repository digests for the image</td> </tr> <tr> <td>.RepoTags</td> <td>Repository tags for the image</td> </tr> <tr> <td>.RootFS ...</td> <td>Structure for the root file system info</td> </tr> <tr> <td>.Size</td> <td>Size of image, in bytes</td> </tr> <tr> <td>.User</td> <td>Default user to execute the image as</td> </tr> <tr> <td>.Version</td> <td>Image Version</td> </tr> <tr> <td>.VirtualSize</td> <td>Virtual size of image, in bytes</td> </tr>
</table>
 <h2>EXAMPLE</h2>
<p>Inspect information on the specified image:</p>

<pre>$ podman image inspect fedora
[
    {
        &quot;Id&quot;: &quot;37e5619f4a8ca9dbc4d6c0ae7890625674a10dbcfb76201399e2aaddb40da17d&quot;,
        &quot;Digest&quot;: &quot;sha256:1b0d4ddd99b1a8c8a80e885aafe6034c95f266da44ead992aab388e6aa91611a&quot;,
        &quot;RepoTags&quot;: [
            &quot;registry.fedoraproject.org/fedora:latest&quot;
        ],
        &quot;RepoDigests&quot;: [
            &quot;registry.fedoraproject.org/fedora@sha256:1b0d4ddd99b1a8c8a80e885aafe6034c95f266da44ead992aab388e6aa91611a&quot;,
            &quot;registry.fedoraproject.org/fedora@sha256:b5290db40008aae9272ad3a6bd8070ef7ecd547c3bef014b894c327960acc582&quot;
        ],
        &quot;Parent&quot;: &quot;&quot;,
        &quot;Comment&quot;: &quot;Created by Image Factory&quot;,
        &quot;Created&quot;: &quot;2021-08-09T05:48:47Z&quot;,
        &quot;Config&quot;: {
            &quot;Env&quot;: [
                &quot;DISTTAG=f34container&quot;,
                &quot;FGC=f34&quot;,
                &quot;container=oci&quot;
            ],
            &quot;Cmd&quot;: [
                &quot;/bin/bash&quot;
            ],
            &quot;Labels&quot;: {
                &quot;license&quot;: &quot;MIT&quot;,
                &quot;name&quot;: &quot;fedora&quot;,
                &quot;vendor&quot;: &quot;Fedora Project&quot;,
                &quot;version&quot;: &quot;34&quot;
            }
        },
        &quot;Version&quot;: &quot;1.10.1&quot;,
        &quot;Author&quot;: &quot;&quot;,
        &quot;Architecture&quot;: &quot;amd64&quot;,
        &quot;Os&quot;: &quot;linux&quot;,
        &quot;Size&quot;: 183852302,
        &quot;VirtualSize&quot;: 183852302,
        &quot;GraphDriver&quot;: {
            &quot;Name&quot;: &quot;overlay&quot;,
            &quot;Data&quot;: {
                &quot;UpperDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay/0203e243f1ca4b6bb49371ecd21363212467ec6d7d3fa9f324cd4e78cc6b5fa2/diff&quot;,
                &quot;WorkDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay/0203e243f1ca4b6bb49371ecd21363212467ec6d7d3fa9f324cd4e78cc6b5fa2/work&quot;
            }
        },
        &quot;RootFS&quot;: {
            &quot;Type&quot;: &quot;layers&quot;,
            &quot;Layers&quot;: [
                &quot;sha256:0203e243f1ca4b6bb49371ecd21363212467ec6d7d3fa9f324cd4e78cc6b5fa2&quot;
            ]
        },
        &quot;Labels&quot;: {
            &quot;license&quot;: &quot;MIT&quot;,
            &quot;name&quot;: &quot;fedora&quot;,
            &quot;vendor&quot;: &quot;Fedora Project&quot;,
            &quot;version&quot;: &quot;34&quot;
        },
        &quot;Annotations&quot;: {},
        &quot;ManifestType&quot;: &quot;application/vnd.docker.distribution.manifest.v2+json&quot;,
        &quot;User&quot;: &quot;&quot;,
        &quot;History&quot;: [
            {
                &quot;created&quot;: &quot;2021-08-09T05:48:47Z&quot;,
                &quot;comment&quot;: &quot;Created by Image Factory&quot;
            }
        ],
        &quot;NamesHistory&quot;: [
            &quot;registry.fedoraproject.org/fedora:latest&quot;
        ]
    }
]
</pre>

<p>Inspect image ID for the specified image:</p>

<pre>$ podman image inspect --format '{{ .Id }}' fedora
37e5619f4a8ca9dbc4d6c0ae7890625674a10dbcfb76201399e2aaddb40da17d
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-image(1)</b>, <b>podman-inspect(1)</b></p>
 <h2>HISTORY</h2>
<p>Sep 2021, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
