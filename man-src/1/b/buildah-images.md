---
title: "buildah-images(1)"
name: "buildah-images"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-images/"
description: "buildah-images – List images in local storage."
---

<p>buildah-images – List images in local storage.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah images [options] [image]</code></pre><h2>DESCRIPTION</h2>
<p>Displays locally stored images, their names, sizes, created date and their IDs. The created date is displayed in the time locale of the local machine.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>Show all images, including intermediate images from a build.</p>

<p><b>--digests</b></p>

<p>Show the image digests.</p>

<p><b>--filter</b>, <b>-f</b>=[]</p>

<p>Filter output based on conditions provided (default []).</p>

<p>Filters:</p>

<p><b>after,since=image</b> <br/> Filter on images created since the given image.</p>

<p><b>before=image</b> <br/> Filter on images created before the given image.</p>

<p><b>dangling=true|false</b> <br/> Show dangling images. An images is considered to be dangling if it has no associated names and tags.</p>

<p><b>id=id</b> <br/> Show image with this specific ID.</p>

<p><b>intermediate=true|false</b> <br/> Show intermediate images. An images is considered to be an indermediate image if it is dangling and has no children.</p>

<p><b>label=key[=value]</b> <br/> Filter by images labels key and/or value.</p>

<p><b>readonly=true|false</b> <br/> Show only read only images or Read/Write images. The default is to show both. Read/Only images can be configured by modifying the &quot;additionalimagestores&quot; in the /etc/containers/storage.conf file.</p>

<p><b>reference=reference</b> <br/> Show images matching the specified reference. Wildcards are supported (e.g., &quot;reference=<i>fedora:3</i>&quot;).</p>

<p><b>--format</b>=&quot;TEMPLATE&quot;</p>

<p>Pretty-print images using a Go template.</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Created</td> <td>Creation date in epoch time</td> </tr> <tr> <td>.CreatedAt</td> <td>Creation date Pretty Formatted</td> </tr> <tr> <td>.CreatedAtRaw</td> <td>Creation date in raw format</td> </tr> <tr> <td>.Digest</td> <td>Image Digest</td> </tr> <tr> <td>.ID</td> <td>Image ID</td> </tr> <tr> <td>.Name</td> <td>Image Name</td> </tr> <tr> <td>.ReadOnly</td> <td>Indicates if image came from a R/O store</td> </tr> <tr> <td>.Size</td> <td>Image Size</td> </tr> <tr> <td>.Tag</td> <td>Image Tag</td> </tr>
</table>

<p><b>--history</b></p>

<p>Display the image name history.</p>

<p><b>--json</b></p>

<p>Display the output in JSON format.</p>

<p><b>--no-trunc</b></p>

<p>Do not truncate output.</p>

<p><b>--noheading</b>, <b>-n</b></p>

<p>Omit the table headings from the listing of images.</p>

<p><b>--quiet</b>, <b>-q</b></p>

<p>Displays only the image IDs.</p>
 <h2>EXAMPLE</h2>
<p>buildah images</p>

<p>buildah images fedora:latest</p>

<p>buildah images --json</p>

<p>buildah images --quiet</p>

<p>buildah images -q --noheading --no-trunc</p>

<p>buildah images --quiet fedora:latest</p>

<p>buildah images --filter dangling=true</p>

<p>buildah images --format &quot;ImageID: {{.ID}}&quot;</p>

<pre>$ buildah images
REPOSITORY                        TAG        IMAGE ID       CREATED        SIZE
registry.access.redhat.com/ubi8   latest     53ce4390f2ad   3 weeks ago    233 MB
docker.io/library/busybox         latest     16ea53ea7c65   3 weeks ago    1.46 MB
quay.io/libpod/testimage          20210610   9f9ec7f2fdef   4 months ago   7.99 MB
</pre>

<pre># buildah images -a
IMAGE NAME                                               IMAGE TAG            IMAGE ID             CREATED AT             SIZE
registry.access.redhat.com/ubi8   latest     53ce4390f2ad   3 weeks ago    233 MB
&lt;none&gt;                                                   &lt;none&gt;               8c6e16890c2b         Jun 13, 2018 15:52     4.42 MB
localhost/test                                           latest               c0cfe75da054         Jun 13, 2018 15:52     4.42 MB
</pre>

<pre># buildah images --format '{{.ID}} {{.CreatedAtRaw}}'
3f53bb00af943dfdf815650be70c0fa7b426e56a66f5e3362b47a129d57d5991 2018-12-20 19:21:30.122610396 -0500 EST
8e09da8f6701d7cde1526d79e3123b0f1109b78d925dfe9f9bac6d59d702a390 2019-01-08 09:22:52.330623532 -0500 EST
</pre>

<pre># buildah images --format '{{.ID}} {{.Name}} {{.Digest}} {{.CreatedAt}} {{.Size}} {{.CreatedAtRaw}}'
3f53bb00af943dfdf815650be70c0fa7b426e56a66f5e3362b47a129d57d5991 docker.io/library/alpine sha256:3d2e482b82608d153a374df3357c0291589a61cc194ec4a9ca2381073a17f58e Dec 20, 2018 19:21 4.67 MB 2018-12-20 19:21:30.122610396 -0500 EST
8e09da8f6701d7cde1526d79e3123b0f1109b78d925dfe9f9bac6d59d702a390 &lt;none&gt; sha256:894532ec56e0205ce68ca7230b00c18aa3c8ee39fcdb310615c60e813057229c Jan 8, 2019 09:22 4.67 MB 2019-01-08 09:22:52.330623532 -0500 EST
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), containers-storage.conf(5)</p>
