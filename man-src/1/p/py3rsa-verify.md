---
title: "py3rsa-verify(1)"
name: "py3rsa-verify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py3rsa-verify/"
description: "py3rsa-verify – verify a signature"
---

<p><b>py3rsa-verify</b> - verify a signature</p> <h2>SYNOPSIS</h2>
<pre><code>py3rsa-verify [OPTION]... PUBLIC_KEY SIGNATURE_FILE</code></pre><h2>DESCRIPTION</h2>
<p>Verify a signature, exit with status 0 upon success, print an error message and exit with status 1 upon error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-i </b><i>INPUT</i>, <b>--input=</b><i>INPUT</i></dt> 
<dd>name of the signed file to verify. Read from stdin if not specified.</dd> 
<dt><b>--keyform=</b><i>KEYFORM</i></dt> 
<dd>key format of the public key - default PEM</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 if signature can be verified, 1 otherwise.</p> <h2>AUTHOR</h2>
<p><b>py3rsa-verify</b> was written by Sybren A. Stuvel &lt;sybren AT stuvel.eu&gt;.</p>
