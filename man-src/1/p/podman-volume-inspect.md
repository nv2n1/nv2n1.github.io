---
title: "podman-volume-inspect(1)"
name: "podman-volume-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-inspect/"
description: "podman-volume-inspect – Get detailed information on one or more volumes"
---

<p>podman-volume-inspect – Get detailed information on one or more volumes</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume inspect [options] volume [...]</code></pre><h2>DESCRIPTION</h2>
<p>Display detailed information on one or more volumes. The output can be formatted using the <b>--format</b> flag and a Go template. To get detailed information about all the existing volumes, use the <b>--all</b> flag. Volumes can be queried individually by providing their full name or a unique partial name.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Inspect all volumes.</p>
 <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Format volume output using Go template</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Anonymous</td> <td>Indicates whether volume is anonymous</td> </tr> <tr> <td>.CreatedAt ...</td> <td>Volume creation time</td> </tr> <tr> <td>.Driver</td> <td>Volume driver</td> </tr> <tr> <td>.GID</td> <td>GID the volume was created with</td> </tr> <tr> <td>.Labels ...</td> <td>Label information associated with the volume</td> </tr> <tr> <td>.LockNumber</td> <td>Number of the volume's Libpod lock</td> </tr> <tr> <td>.MountCount</td> <td>Number of times the volume is mounted</td> </tr> <tr> <td>.Mountpoint</td> <td>Source of volume mount point</td> </tr> <tr> <td>.Name</td> <td>Volume name</td> </tr> <tr> <td>.NeedsChown</td> <td>Indicates volume will be chowned on next use</td> </tr> <tr> <td>.NeedsCopyUp</td> <td>Indicates data at the destination will be copied into the volume on next use</td> </tr> <tr> <td>.Options ...</td> <td>Volume options</td> </tr> <tr> <td>.Scope</td> <td>Volume scope</td> </tr> <tr> <td>.Status ...</td> <td>Status of the volume</td> </tr> <tr> <td>.StorageID</td> <td>StorageID of the volume</td> </tr> <tr> <td>.Timeout</td> <td>Timeout of the volume</td> </tr> <tr> <td>.UID</td> <td>UID the volume was created with</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Inspect named volume.</p>

<pre>$ podman volume inspect myvol
[
     {
          &quot;Name&quot;: &quot;myvol&quot;,
          &quot;Driver&quot;: &quot;local&quot;,
          &quot;Mountpoint&quot;: &quot;/home/myusername/.local/share/containers/storage/volumes/myvol/_data&quot;,
          &quot;CreatedAt&quot;: &quot;2023-03-13T16:26:48.423069028-04:00&quot;,
          &quot;Labels&quot;: {},
          &quot;Scope&quot;: &quot;local&quot;,
          &quot;Options&quot;: {},
          &quot;MountCount&quot;: 0,
          &quot;NeedsCopyUp&quot;: true,
          &quot;NeedsChown&quot;: true
     }
]
</pre>

<p>Inspect all volumes.</p>

<pre>$ podman volume inspect --all
[
     {
          &quot;Name&quot;: &quot;myvol&quot;,
          &quot;Driver&quot;: &quot;local&quot;,
          &quot;Mountpoint&quot;: &quot;/home/myusername/.local/share/containers/storage/volumes/myvol/_data&quot;,
          &quot;CreatedAt&quot;: &quot;2023-03-13T16:26:48.423069028-04:00&quot;,
          &quot;Labels&quot;: {},
          &quot;Scope&quot;: &quot;local&quot;,
          &quot;Options&quot;: {},
          &quot;MountCount&quot;: 0,
          &quot;NeedsCopyUp&quot;: true,
          &quot;NeedsChown&quot;: true
     }
]
</pre>

<p>Inspect named volume and display its Driver and Scope field.</p>

<pre>$ podman volume inspect --format &quot;{{.Driver}} {{.Scope}}&quot; myvol
local local
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b>, <b>podman-inspect(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
