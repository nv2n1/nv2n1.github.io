---
title: "podman-secret-ls(1)"
name: "podman-secret-ls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-secret-ls/"
description: "podman-secret-ls – List all available secrets"
---

<p>podman-secret-ls – List all available secrets</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman secret ls [options]</code></pre><h2>DESCRIPTION</h2>
<p>Lists all the secrets that exist. The output can be formatted to a Go template using the <b>--format</b> option.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b>, <b>-f</b>=<i>filter=value</i></h3>
<p>Filter output based on conditions given. Multiple filters can be given with multiple uses of the --filter option.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>name</td> <td>[Name] Secret name (accepts regex)</td> </tr> <tr> <td>id</td> <td>[ID] Full or partial secret ID</td> </tr>
</table>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Format secret output using Go template.</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.CreatedAt</td> <td>When secret was created (relative timestamp, human-readable)</td> </tr> <tr> <td>.Driver</td> <td>Driver name (string)</td> </tr> <tr> <td>.ID</td> <td>ID of secret</td> </tr> <tr> <td>.Name</td> <td>Name of secret</td> </tr> <tr> <td>.UpdatedAt</td> <td>When secret was last updated (relative timestamp, human-readable)</td> </tr>
</table>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Print secret IDs only.</p>
 <h2>EXAMPLES</h2>
<p>List all secrets.</p>

<pre>$ podman secret ls
</pre>

<p>List the name field of all secrets.</p>

<pre>$ podman secret ls --format &quot;{{.Name}}&quot;
</pre>

<p>List all secrets whose name includes the specified string.</p>

<pre>$ podman secret ls --filter name=confidential
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-secret(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>
