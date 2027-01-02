---
title: "ostree-gpg-sign(1)"
name: "ostree-gpg-sign"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-gpg-sign/"
description: "ostree-gpg-sign – Sign a commit"
---

<p>ostree-gpg-sign – Sign a commit</p> <h2>SYNOPSIS</h2>
<pre><code>ostree gpg-sign [OPTIONS...] {COMMIT} {KEY-ID...}</code></pre><h2>DESCRIPTION</h2>
<p>Add a new signature to a commit for each specified GPG key. Note that currently, this will append a new signature even if the commit is already signed with a given key.</p> <h2>OPTIONS</h2>
<p><b>--delete</b></p>
<p>Delete signatures having any of the GPG KEY-IDs.</p>
<p><b>--gpg-homedir</b>=&quot;HOMEDIR&quot;</p>
<p>GPG Homedir to use when looking for keyrings.</p>
