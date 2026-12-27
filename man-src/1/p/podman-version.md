---
title: "podman-version(1)"
name: "podman-version"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-version/"
description: "podman-version – Display the Podman version information"
---

<p>podman-version – Display the Podman version information</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman version [options]</code></pre><h2>DESCRIPTION</h2>
<p>Shows the following information: Remote API Version, Version, Go Version, Git Commit, Build Time, OS, and Architecture.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Change output format to &quot;json&quot; or a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Client ...</td> <td>Version of local podman</td> </tr> <tr> <td>.Server ...</td> <td>Version of remote podman</td> </tr>
</table>

<p>Each of the above fields branch deeper into further subfields such as .Version, .APIVersion, .GoVersion, and more.</p>
 <h2>Example</h2>
<p>A sample output of the <b>version</b> command:</p>

<pre>$ podman version
Version:      2.0.0
API Version:  1
Go Version:   go1.14.2
Git Commit:   4520664f63c3a7f9a80227715359e20069d95542
Built:        Tue May 19 10:48:59 2020
OS/Arch:      linux/amd64
</pre>

<p>Filtering out only the version:</p>

<pre>$ podman version --format '{{.Client.Version}}'
2.0.0
</pre>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Added --format flag by Tomas Tomecek ttomecek@redhat.com ⟨mailto:ttomecek@redhat.com⟩ July 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
