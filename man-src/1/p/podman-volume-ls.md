---
title: "podman-volume-ls(1)"
name: "podman-volume-ls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-ls/"
description: "podman-volume-ls – List all the available volumes"
---

<p>podman-volume-ls – List all the available volumes</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume ls [options]</code></pre><h2>DESCRIPTION</h2>
<p>Lists all the volumes that exist. The output can be filtered using the <b>--filter</b> flag and can be formatted to either JSON or a Go template using the <b>--format</b> flag. Use the <b>--quiet</b> flag to print only the volume names.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what volumes are shown in the output. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive, with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Volumes can be filtered by the following attributes:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>dangling</td> <td>[Dangling] Matches all volumes not referenced by any containers</td> </tr> <tr> <td>driver</td> <td>[Driver] Matches volumes based on their driver</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a volume</td> </tr> <tr> <td>name</td> <td>[Name] Volume name (accepts regex)</td> </tr> <tr> <td>opt</td> <td>Matches a storage driver options</td> </tr> <tr> <td>scope</td> <td>Filters volume by scope</td> </tr> <tr> <td>after/since</td> <td>Filter by volumes created after the given VOLUME (name or tag)</td> </tr> <tr> <td>until</td> <td>Filter by volumes created before given timestamp</td> </tr>
</table>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Format volume output using Go template.</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Anonymous</td> <td>Indicates whether volume is anonymous</td> </tr> <tr> <td>.CreatedAt ...</td> <td>Volume creation time</td> </tr> <tr> <td>.Driver</td> <td>Volume driver</td> </tr> <tr> <td>.GID</td> <td>GID of volume</td> </tr> <tr> <td>.InspectVolumeData ...</td> <td>Don't use</td> </tr> <tr> <td>.Labels ...</td> <td>Label information associated with the volume</td> </tr> <tr> <td>.LockNumber</td> <td>Number of the volume's Libpod lock</td> </tr> <tr> <td>.MountCount</td> <td>Number of times the volume is mounted</td> </tr> <tr> <td>.Mountpoint</td> <td>Source of volume mount point</td> </tr> <tr> <td>.Name</td> <td>Volume name</td> </tr> <tr> <td>.NeedsChown</td> <td>Indicates whether volume needs to be chowned</td> </tr> <tr> <td>.NeedsCopyUp</td> <td>Indicates if volume needs to be copied up to</td> </tr> <tr> <td>.Options ...</td> <td>Volume options</td> </tr> <tr> <td>.Scope</td> <td>Volume scope</td> </tr> <tr> <td>.Status ...</td> <td>Status of the volume</td> </tr> <tr> <td>.StorageID</td> <td>StorageID of the volume</td> </tr> <tr> <td>.Timeout</td> <td>Timeout of the volume</td> </tr> <tr> <td>.UID</td> <td>UID of volume</td> </tr> <tr> <td>.VolumeConfigResponse ...</td> <td>Don't use</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Print volume output in quiet mode. Only print the volume names.</p>
 <h2>EXAMPLES</h2>
<p>List all volumes.</p>

<pre>$ podman volume ls
</pre>

<p>List all volumes and display content as json format.</p>

<pre>$ podman volume ls --format json
</pre>

<p>List all volumes and display their Driver and Scope fields</p>

<pre>$ podman volume ls --format &quot;{{.Driver}} {{.Scope}}&quot;
</pre>

<p>List volumes with the name foo and label blue.</p>

<pre>$ podman volume ls --filter name=foo,label=blue
</pre>

<p>List volumes with the label key=value.</p>

<pre>$ podman volume ls --filter label=key=value
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
