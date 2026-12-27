---
title: "podman-farm-list(1)"
name: "podman-farm-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-farm-list/"
description: "podman-farm-list – List the existing farms"
---

<p>podman-farm-list – List the existing farms</p>
 <h2>SYNOPSIS</h2>
<p>podman farm list [options]</p><p>podman farm ls [options]</p><h2>DESCRIPTION</h2>
<p>List all the existing farms.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Connections</td> <td>List of all system connections in the farm</td> </tr> <tr> <td>.Default</td> <td>Indicates whether farm is the default</td> </tr> <tr> <td>.Name</td> <td>Farm name</td> </tr> <tr> <td>.ReadWrite</td> <td>Indicates if this farm can be modified using the podman farm commands</td> </tr>
</table>
 <h2>EXAMPLE</h2>
<p>List all farms:</p>

<pre>$ podman farm list
Name        Connections  Default     ReadWrite
farm1       [f38 f37]    false       true
farm2       [f37]        true        true
</pre>

<p>Show farms in JSON format:</p>

<pre>$ podman farm list --format json
[
  {
    &quot;Name&quot;: &quot;farm1&quot;,
    &quot;Connections&quot;: [
      &quot;f38&quot;,
      &quot;f37&quot;
    ],
    &quot;Default&quot;: false,
    &quot;ReadWrite&quot;: true
  },
  {
    &quot;Name&quot;: &quot;farm2&quot;,
    &quot;Connections&quot;: [
      &quot;f37&quot;
    ],
    &quot;Default&quot;: true,
    &quot;ReadWrite&quot;: true
  }
]
</pre>

<p>Show only farm names:</p>

<pre>$ podman farm list --format &quot;{{.Name}}&quot;
farm1
farm2
</pre>

<p>Show detailed farm information:</p>

<pre>$ podman farm list --format &quot;Farm: {{.Name}} (Default: {{.Default}}, ReadWrite: {{.ReadWrite}})\nConnections: {{.Connections}}&quot;
Farm: farm1 (Default: false, ReadWrite: true)
Connections: [f38 f37]
Farm: farm2 (Default: true, ReadWrite: true)
Connections: [f37]
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-farm(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2023, Originally compiled by Urvashi Mohnani (umohnani at redhat dot com)</p>
