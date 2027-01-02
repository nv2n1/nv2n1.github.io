---
title: "buildah-containers(1)"
name: "buildah-containers"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-containers/"
description: "buildah-containers – List the working containers and their base images."
---

<p>buildah-containers – List the working containers and their base images.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah containers [options]</code></pre><h2>DESCRIPTION</h2>
<p>Lists containers which appear to be Buildah working containers, their names and IDs, and the names and IDs of the images from which they were initialized.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>List information about all containers, including those which were not created by and are not being used by Buildah. Containers created by Buildah are denoted with an '*' in the 'BUILDER' column.</p>

<p><b>--filter</b>, <b>-f</b></p>

<p>Filter output based on conditions provided.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID</td> </tr> <tr> <td>name</td> <td>[Name] Container's name</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container</td> </tr>
</table>

<p><b>--format</b></p>

<p>Pretty-print containers using a Go template.</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.ContainerID</td> <td>Container ID</td> </tr> <tr> <td>.Builder</td> <td>Whether container was created by buildah</td> </tr> <tr> <td>.ImageID</td> <td>Image ID</td> </tr> <tr> <td>.ImageName</td> <td>Image name</td> </tr> <tr> <td>.ContainerName</td> <td>Container name</td> </tr>
</table>

<p><b>--json</b></p>

<p>Output in JSON format.</p>

<p><b>--noheading</b>, <b>-n</b></p>

<p>Omit the table headings from the listing of containers.</p>

<p><b>--notruncate</b></p>

<p>Do not truncate IDs and image names in the output.</p>

<p><b>--quiet</b>, <b>-q</b></p>

<p>Displays only the container IDs.</p>
 <h2>EXAMPLE</h2>
<p>buildah containers</p>

<pre>CONTAINER ID  BUILDER  IMAGE ID     IMAGE NAME                       CONTAINER NAME
ccf84de04b80     *     53ce4390f2ad registry.access.redhat.com/ub... ubi8-working-container
45be1d806fc5     *     16ea53ea7c65 docker.io/library/busybox:latest busybox-working-container
</pre>

<p>buildah containers --quiet</p>

<pre>ccf84de04b80c309ce6586997c79a769033dc4129db903c1882bc24a058438b8
45be1d806fc533fcfc2beee77e424d87e5990d3ce9214d6b374677d6630bba07
</pre>

<p>buildah containers -q --noheading --notruncate</p>

<pre>ccf84de04b80c309ce6586997c79a769033dc4129db903c1882bc24a058438b8
45be1d806fc533fcfc2beee77e424d87e5990d3ce9214d6b374677d6630bba07
</pre>

<p>buildah containers --json</p>

<pre>[
    {
        &quot;id&quot;: &quot;ccf84de04b80c309ce6586997c79a769033dc4129db903c1882bc24a058438b8&quot;,
        &quot;builder&quot;: true,
        &quot;imageid&quot;: &quot;53ce4390f2adb1681eb1a90ec8b48c49c015e0a8d336c197637e7f65e365fa9e&quot;,
        &quot;imagename&quot;: &quot;registry.access.redhat.com/ubi8:latest&quot;,
        &quot;containername&quot;: &quot;ubi8-working-container&quot;
    },
    {
        &quot;id&quot;: &quot;45be1d806fc533fcfc2beee77e424d87e5990d3ce9214d6b374677d6630bba07&quot;,
        &quot;builder&quot;: true,
        &quot;imageid&quot;: &quot;16ea53ea7c652456803632d67517b78a4f9075a10bfdc4fc6b7b4cbf2bc98497&quot;,
        &quot;imagename&quot;: &quot;docker.io/library/busybox:latest&quot;,
        &quot;containername&quot;: &quot;busybox-working-container&quot;
    }
]
</pre>

<p>buildah containers --format &quot;{{.ContainerID}} {{.ContainerName}}&quot;</p>

<pre>ccf84de04b80c309ce6586997c79a769033dc4129db903c1882bc24a058438b8   ubi8-working-container
45be1d806fc533fcfc2beee77e424d87e5990d3ce9214d6b374677d6630bba07   busybox-working-container
</pre>

<p>buildah containers --format &quot;Container ID: {{.ContainerID}}&quot;</p>

<pre>Container   ID:   ccf84de04b80c309ce6586997c79a769033dc4129db903c1882bc24a058438b8
Container   ID:   45be1d806fc533fcfc2beee77e424d87e5990d3ce9214d6b374677d6630bba07
</pre>

<p>buildah containers --filter ancestor=ubuntu</p>

<pre>CONTAINER ID  BUILDER  IMAGE ID     IMAGE NAME                       CONTAINER NAME
fbfd3505376e     *     0ff04b2e7b63 docker.io/library/ubuntu:latest  ubuntu-working-container
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1)</p>
