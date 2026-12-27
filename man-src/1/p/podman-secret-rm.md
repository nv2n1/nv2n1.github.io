---
title: "podman-secret-rm(1)"
name: "podman-secret-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-secret-rm/"
description: "podman-secret-rm – Remove one or more secrets"
---

<p>podman-secret-rm – Remove one or more secrets</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman secret rm [options] secret [...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more secrets.</p>

<p><b>podman secret rm</b> is safe to use on secrets that are in use by a container. The created container has access to the secret data because secrets are copied and mounted into the container when a container is created. If a secret is deleted and another secret is created with the same name, the secret inside the container does not change; the old secret value still remains.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all existing secrets.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Ignore errors when specified secrets are not present.</p>
 <h2>EXAMPLES</h2>
<p>Remove secrets mysecret1 and mysecret2.</p>

<pre>$ podman secret rm mysecret1 mysecret2
</pre>

<p>Remove all secrets</p>

<pre>$ podman secret rm --all
3fa78977c813cca1d5b1a4570
4ee314533b16a47d0d8c6e775
</pre>

<p>Removes the specified secrets. No error is thrown if a non-existent secret is included.</p>

<pre>$ podman secret rm --ignore mysecret1 mysecret2 non_existent_secret
9bb0cad56c4a610da8ebca0cc
3c497981215f1b5dd9ce19cde
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-secret(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>
