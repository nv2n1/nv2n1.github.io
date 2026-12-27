---
title: "podman-secret-exists(1)"
name: "podman-secret-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-secret-exists/"
description: "podman-secret-exists – Check if the given secret exists"
---

<p>podman-secret-exists – Check if the given secret exists</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman secret exists secret</code></pre><h2>DESCRIPTION</h2>
<p><b>podman secret exists</b> checks if a secret exists. Podman returns an exit code of <b>0</b> when the secret is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was another issue.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLE</h2>
<p>Check if a secret called <b>mysecret</b> exists (the secret does actually exist).</p>

<pre>$ podman secret exists mysecret
$ echo $?
0
$
</pre>

<p>Check if a secret called <b>mypassword</b> exists (the secret does not actually exist).</p>

<pre>$ podman secret exists mypassword
$ echo $?
1
$
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-secret(1)</b></p>
 <h2>HISTORY</h2>
<p>April 2023, Originally compiled by Ygal Blum <b>&lt;ygal.blum@gmail.com&gt;</b></p>
