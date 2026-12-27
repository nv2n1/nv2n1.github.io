---
title: "podman-manifest-rm(1)"
name: "podman-manifest-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-rm/"
description: "podman-manifest-rm – Remove manifest list or image index from local storage"
---

<p>podman-manifest-rm – Remove manifest list or image index from local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest rm [options] list-or-index [...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more locally stored manifest lists.</p>
 <h2>OPTIONS</h2> <h3><b>--ignore</b>, <b>-i</b></h3>
<p>If a specified manifest does not exist in the local storage, ignore it and do not throw an error.</p>
 <h2>EXAMPLES</h2>
<pre>podman manifest rm listid
</pre>

<pre>podman manifest rm --ignore listid1 listid2
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b>, <b>containers-storage.conf(5)</b></p>
