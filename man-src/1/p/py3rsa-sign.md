---
title: "py3rsa-sign(1)"
name: "py3rsa-sign"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py3rsa-sign/"
description: "py3rsa-sign – sign a file"
---

<p><b>py3rsa-sign</b> - sign a file</p> <h2>SYNOPSIS</h2>
<pre><code>py3rsa-sign [OPTION]... PRIVATE_KEY HASH_METHOD</code></pre><h2>DESCRIPTION</h2>
<p>Sign a file, output the signature. Choose the hash method from MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-i </b><i>INPUT</i>, <b>--input=</b><i>INPUT</i></dt> 
<dd>name of the file to sign. read from stdin if not specified.</dd> 
<dt><b>-i </b><i>OUTPUT</i>, <b>--output=</b><i>OUTPUT</i></dt> 
<dd>name of the file to write the signature to. write to stdout if this option is not present.</dd> 
<dt><b>--keyform=</b><i>KEYFORM</i></dt> 
<dd>key format of the private key - default PEM</dd>
</dl> <h2>AUTHOR</h2>
<p><b>py3rsa-sign</b> was written by Sybren A. Stuvel &lt;sybren AT stuvel.eu&gt;.</p>
