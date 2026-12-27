---
title: "podman-artifact-rm(1)"
name: "podman-artifact-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-rm/"
description: "podman-artifact-rm – Remove one or more OCI artifacts from local storage"
---

<p>podman-artifact-rm – Remove one or more OCI artifacts from local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact rm [options] name</code></pre><h2>DESCRIPTION</h2>
<p>Remove one or more artifacts from the local artifact store. The input may be the fully qualified artifact name or a full or partial artifact digest.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all artifacts in the local store. The use of this option conflicts with providing a name or digest of the artifact.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Remove artifacts in the local store, ignoring errors when trying to remove artifacts that do not exist.</p>
 <h2>EXAMPLES</h2>
<p>Remove an artifact by name.</p>

<pre>$ podman artifact rm quay.io/artifact/foobar2:test
Deleted: e7b417f49fc24fc7ead6485da0ebd5bc4419d8a3f394c169fee5a6f38faa4056
</pre>

<p>Remove multiple artifacts by their shortened IDs.</p>

<pre>$ podman artifact rm c4dfb1609ee2 93fd78260bd1 c0ed59d05ff7
</pre>

<p>Remove an artifact by partial digest.</p>

<pre>$ podman artifact rm e7b417f49fc
Deleted: e7b417f49fc24fc7ead6485da0ebd5bc4419d8a3f394c169fee5a6f38faa4056
</pre>

<p>Remove all artifacts in local storage.</p>

<pre>$ podman artifact rm -a
Deleted: cee15f7c5ce3e86ae6ce60d84bebdc37ad34acfa9a2611cf47501469ac83a1ab
Deleted: 72875f8f6f78d5b8ba98b2dd2c0a6f395fde8f05ff63a1df580d7a88f5afa97b
</pre>

<p>Remove artifacts ignoring the errors if the artifact does not exist.</p>

<pre>$ podman artifact rm -i 3f78d5b8ba98b2
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b></p>
 <h2>HISTORY</h2>
<p>Jan 2025, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
