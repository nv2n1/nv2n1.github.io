---
title: "ostree-sign(1)"
name: "ostree-sign"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-sign/"
description: "ostree-sign – Sign a commit"
---

<p>ostree-sign – Sign a commit</p> <h2>SYNOPSIS</h2>
<pre><code>ostree sign [OPTIONS...] {COMMIT} {KEY-ID...}</code></pre><h2>DESCRIPTION</h2>
<p>Add a new signature to a commit. Note that currently, this will append a new signature even if the commit is already signed with a given key.</p>
<p>For `ed25519` and `spki`, there are several &quot;well-known&quot; system places for trusted and revoked public keys as listed below.</p>
<p>Files:</p>

<p>•/etc/ostree/trusted.<i>SIGN-TYPE</i></p>

<p>•/etc/ostree/revoked.<i>SIGN-TYPE</i></p>

<p>•/usr/share/ostree/trusted.<i>SIGN-TYPE</i></p>

<p>•/usr/share/ostree/revoked.<i>SIGN-TYPE</i></p>
<p>Directories containing files with keys:</p>

<p>•/etc/ostree/trusted.<i>SIGN-TYPE</i>.d</p>

<p>•/etc/ostree/revoked.<i>SIGN-TYPE</i>.d</p>

<p>•/usr/share/ostree/trusted.<i>SIGN-TYPE</i>.d</p>

<p>•/usr/share/ostree/revoked.<i>SIGN-TYPE</i>.d</p>
<p>The format of those files depends on the signature mechanism; for `ed25519`, keys are stored in the base64 encoding per line, while for `spki` they are stored in the PEM &quot;PUBLIC KEY&quot; encoding.</p> <h2>OPTIONS</h2>
<p><b>KEY-ID</b></p> <p><b>for ed25519 and spki:</b></p>
<p>base64-encoded secret (for signing) or public key (for verifying).</p>
<p><b>for dummy:</b></p>
<p>ASCII-string used as secret key and public key.</p>
 <p><b>--verify</b></p>
<p>Verify signatures</p>
<p><b>-s, --sign-type</b></p>
<p>Use particular signature mechanism. Currently available ed25519, spki, and dummy signature types. The default is ed25519.</p>
<p><b>--keys-file</b></p>
<p>Read key(s) from file filename. Valid for ed25519 and spki signature types. This file must contain base64-encoded secret key(s) (for signing) or public key(s) (for verifying) per line.</p>
<p><b>--keys-dir</b></p>
<p>Redefine the system path, where to search files and subdirectories with well-known and revoked keys.</p>
