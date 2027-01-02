---
title: "py3rsa-encrypt(1)"
name: "py3rsa-encrypt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py3rsa-encrypt/"
description: "py3rsa-encrypt – encrypt a file"
---

<p><b>py3rsa-encrypt</b> - encrypt a file</p> <h2>SYNOPSIS</h2>
<pre><code>py3rsa-encrypt [OPTION]... PUBLIC_KEY</code></pre><h2>DESCRIPTION</h2>
<p>Encrypt a file. The file must be shorter than the key length in order to be encrypted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-i </b><i>INPUT</i>, <b>--input=</b><i>INPUT</i></dt> 
<dd>name of the file to encrypt. read from stdin if not specified.</dd> 
<dt><b>-i </b><i>OUTPUT</i>, <b>--output=</b><i>OUTPUT</i></dt> 
<dd>name of the file to write the encrypted file to. write to stdout if this option is not present.</dd> 
<dt><b>--keyform=</b><i>KEYFORM</i></dt> 
<dd>key format of the public key - default PEM</dd>
</dl> <h2>AUTHOR</h2>
<p><b>py3rsa-encrypt</b> was written by Sybren A. Stuvel &lt;sybren AT stuvel.eu&gt;.</p>
