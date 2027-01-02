---
title: "ostree-static-delta(1)"
name: "ostree-static-delta"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-static-delta/"
description: "ostree-static-delta – Manage static delta files"
---

<p>ostree-static-delta – Manage static delta files</p> <h2>SYNOPSIS</h2>
<p>ostree static-delta list</p><p>ostree static-delta show</p><p>ostree static-delta delete</p><p>ostree static-delta generate {--to=REV} [OPTIONS...]</p><p>ostree static-delta apply-offline [OPTIONS...] {PATH} [KEY-ID...]</p><p>ostree static-delta verify [OPTIONS...] {STATIC-DELTA} [KEY-ID...]</p><h2>DESCRIPTION</h2>
<p>List and manipulate static delta files.</p> <h2>'GENERATE' OPTIONS</h2>
<p><b>--from</b>=&quot;REV&quot;</p>
<p>Create delta from revision REV.</p>
<p><b>--to</b>=&quot;REV&quot;</p>
<p>Create delta to revision REV. (This option is required.) The delta is from the parent of REV, unless specified otherwise by <b>--from</b> or <b>--empty</b>.</p>
<p><b>--empty</b></p>
<p>Create delta from scratch.</p>
<p><b>--max-usize</b>=SIZE</p>
<p>Maximum uncompressed size in megabytes.</p>
<p><b>--sign-type</b>=ENGINE</p>
<p>Use particular signature engine. Currently available ed25519 and dummy signature types. The default is ed25519.</p>
<p><b>--sign</b>=&quot;KEY-ID&quot;</p>
<p>There KEY-ID is:</p><p><b>for ed25519:</b></p>
<p>base64-encoded secret key for signing.</p>
<p><b>for dummy:</b></p>
<p>ASCII-string used as secret key.</p>
 <h2>'APPLY-OFFLINE' OPTIONS</h2>
<p><b>KEY-ID</b></p> <p><b>for ed25519:</b></p>
<p>base64-encoded public key for verifying.</p>
<p><b>for dummy:</b></p>
<p>ASCII-string used as public key.</p>
 <p><b>--sign-type</b>=ENGINE</p>
<p>Use particular signature engine. Currently available ed25519 and dummy signature types.</p>
<p><b>--keys-file</b></p>
<p>Read key(s) from file filename. Valid for ed25519 signature type. For ed25519 this file must contain base64-encoded public key(s) per line for verifying.</p>
<p><b>--keys-dir</b></p>
<p>Redefine the system path, where to search files and subdirectories with well-known and revoked keys.</p> <h2>'VERIFY' OPTIONS</h2>
<p><b>KEY-ID</b></p> <p><b>for ed25519:</b></p>
<p>base64-encoded public key for verifying.</p>
<p><b>for dummy:</b></p>
<p>ASCII-string used as public key.</p>
 <p><b>--sign-type</b>=ENGINE</p>
<p>Use particular signature engine. Currently available ed25519 and dummy signature types. The default is ed25519.</p>
<p><b>--keys-file</b></p>
<p>Read key(s) from file filename. Valid for ed25519 signature type. For ed25519 this file must contain base64-encoded public key(s) per line for verifying.</p>
<p><b>--keys-dir</b></p>
<p>Redefine the system path, where to search files and subdirectories with well-known and revoked keys.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree static-delta</b></p>
 <pre>        (No static deltas)</pre>
