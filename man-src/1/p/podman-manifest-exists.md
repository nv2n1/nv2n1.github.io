---
title: "podman-manifest-exists(1)"
name: "podman-manifest-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-exists/"
description: "podman-manifest-exists – Check if the given manifest list exists in local storage"
---

<p>podman-manifest-exists – Check if the given manifest list exists in local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest exists manifest</code></pre><h2>DESCRIPTION</h2>
<p><b>podman manifest exists</b> checks if a manifest list exists on local storage. Podman returns an exit code of <b>0</b> when the manifest is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was another issue.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement.</p>
 <h2>EXAMPLE</h2>
<p>Check if a manifest list called <b>list1</b> exists (the manifest list does actually exist):</p>

<pre>$ podman manifest exists list1
$ echo $?
0
</pre>

<p>Check if a manifest called <b>mylist</b> exists (the manifest list does not actually exist):</p>

<pre>$ podman manifest exists mylist
$ echo $?
1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2021, Originally compiled by Paul Holzinger <b>&lt;paul.holzinger@web.de&gt;</b></p>
