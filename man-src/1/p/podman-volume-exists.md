---
title: "podman-volume-exists(1)"
name: "podman-volume-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-exists/"
description: "podman-volume-exists – Check if the given volume exists"
---

<p>podman-volume-exists – Check if the given volume exists</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume exists volume</code></pre><h2>DESCRIPTION</h2>
<p><b>podman volume exists</b> checks if a volume exists. Podman returns an exit code of <b>0</b> when the volume is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was another issue.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLE</h2>
<p>Check if a volume called <b>myvol</b> exists (the volume does actually exist).</p>

<pre>$ podman volume exists myvol
$ echo $?
0
$
</pre>

<p>Check if a volume called <b>mysql</b> exists (the volume does not actually exist).</p>

<pre>$ podman volume exists mysql
$ echo $?
1
$
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2021, Originally compiled by Paul Holzinger <b>&lt;paul.holzinger@web.de&gt;</b></p>
