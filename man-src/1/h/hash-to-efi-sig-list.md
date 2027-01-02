---
title: "hash-to-efi-sig-list(1)"
name: "hash-to-efi-sig-list"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hash-to-efi-sig-list/"
description: "hash-efi-sig-list – create a hash signature list entry from a binary"
---

<p>hash-efi-sig-list – create a hash signature list entry from a binary</p> <h2>SYNOPSIS</h2>
<pre><code>hash-to-efi-sig-list efi-binary [efi-binary ...] efi-signature-list</code></pre><h2>DESCRIPTION</h2>
<p>Produce an EFI Signature List file containing the sha256 hash of the passed in EFI binary</p> <h2>OPTIONS</h2>
<p>none</p> <h2>EXAMPLES</h2>
<p>To create a hash efi-signature-list in the file hash.esl from the binary HelloWorld.efi do</p>
<p>hash-efi-sig-list HelloWorld.efi hash.esl</p>
<p>This hash file can now be placed directly (or as an update) into the db variables with UpdateVar</p> <h2>SEE ALSO</h2>
<p>sign-efi-sig-list(1) for details on how to produce authenticated update files for the db variable.</p>
