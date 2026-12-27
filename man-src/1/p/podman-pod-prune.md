---
title: "podman-pod-prune(1)"
name: "podman-pod-prune"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-prune/"
description: "podman-pod-prune – Remove all stopped pods and their containers"
---

<p>podman-pod-prune – Remove all stopped pods and their containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod prune [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman pod prune</b> removes all stopped pods and their containers from local storage.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>Force removal of all running pods and their containers. The default is false.</p>
 <h2>EXAMPLES</h2>
<p>Remove all stopped pods and their containers from local storage.</p>

<pre>$ sudo podman pod prune
WARNING! This will remove all stopped/exited pods..
Are you sure you want to continue? [y/N] y
22b8813332948064b6566370088c5e0230eeaf15a58b1c5646859fd9fc364fe7
2afb26869fe5beab979c234afb75c7506063cd4655b1a73557c9d583ff1aebe9
49161ad2a722cf18722f0e17199a9e840703a17d1158cdeda502b6d54080f674
5ca429f37fb83a9f54eea89e3a9102b7780a6e6ae5f132db0672da551d862c4a
6bb06573787efb8b0675bc88ebf8361f1a56d3ac7922d1a6436d8f59ffd955f1
</pre>

<p>Force removal of all running pods and their containers.</p>

<pre>$ sudo podman pod prune --force
22b8813332948064b6566370088c5e0230eeaf15a58b1c5646859fd9fc364fe7
2afb26869fe5beab979c234afb75c7506063cd4655b1a73557c9d583ff1aebe9
49161ad2a722cf18722f0e17199a9e840703a17d1158cdeda502b6d54080f674
5ca429f37fb83a9f54eea89e3a9102b7780a6e6ae5f132db0672da551d862c4a
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b></p>
 <h2>HISTORY</h2>
<p>April 2019, Originally compiled by Peter Hunt (pehunt at redhat dot com)</p>
