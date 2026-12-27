---
title: "podman-artifact(1)"
name: "podman-artifact"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact/"
description: "podman-artifact – Manage OCI artifacts"
---

<p>podman-artifact – Manage OCI artifacts</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact subcommand</code></pre><h2>DESCRIPTION</h2>
<p><b>podman artifact</b> is a set of subcommands that manage OCI artifacts.</p>

<p>OCI artifacts are a common way to distribute files that are associated with OCI images and containers. Podman is capable of managing (pulling, inspecting, pushing) these artifacts from its local &quot;artifact store&quot;.</p>
 <h2>SUBCOMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>add</td> <td>podman-artifact-add(1)</td> <td>Add an OCI artifact to local artifact store</td> </tr> <tr> <td>extract</td> <td>podman-artifact-extract(1)</td> <td>Extract an OCI artifact to a local path</td> </tr> <tr> <td>inspect</td> <td>podman-artifact-inspect(1)</td> <td>Inspect an OCI artifact</td> </tr> <tr> <td>ls</td> <td>podman-artifact-ls(1)</td> <td>List OCI artifacts in local store</td> </tr> <tr> <td>pull</td> <td>podman-artifact-pull(1)</td> <td>Pulls an artifact from a registry and stores it locally</td> </tr> <tr> <td>push</td> <td>podman-artifact-push(1)</td> <td>Push an OCI artifact from local storage to an image registry</td> </tr> <tr> <td>rm</td> <td>podman-artifact-rm(1)</td> <td>Remove one or more OCI artifacts from local storage</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>Sept 2024, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
