---
title: "py3rsa-decrypt(1)"
name: "py3rsa-decrypt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py3rsa-decrypt/"
description: "py3rsa-decrypt – decrypt a file"
---

<p><b>py3rsa-decrypt</b> - decrypt a file</p> <h2>SYNOPSIS</h2>
<pre><code>py3rsa-decrypt [OPTION]... PRIVATE_KEY</code></pre><h2>DESCRIPTION</h2>
<p>Decrypt a file. The original file must be shorter than the key length in order to have been encrypted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-i </b><i>INPUT</i>, <b>--input=</b><i>INPUT</i></dt> 
<dd>name of the file to decrypt. read from stdin if not specified.</dd> 
<dt><b>-o </b><i>OUTPUT</i>, <b>--output=</b><i>OUTPUT</i></dt> 
<dd>name of the file to write the decrypted file to. write to stdout if this option is not present.</dd> 
<dt><b>--keyform=</b><i>KEYFORM</i></dt> 
<dd>key format of the private key - default PEM</dd>
</dl> <h2>AUTHOR</h2>
<p><b>py3rsa-decrypt</b> was written by Sybren A. Stuvel &lt;sybren AT stuvel.eu&gt;.</p>
