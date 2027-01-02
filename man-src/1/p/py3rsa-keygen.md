---
title: "py3rsa-keygen(1)"
name: "py3rsa-keygen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py3rsa-keygen/"
description: "py3rsa-keygen – generate a new RSA keypair"
---

<p><b>py3rsa-keygen</b> - generate a new RSA keypair</p> <h2>SYNOPSIS</h2>
<pre><code>py3rsa-keygen [OPTION]... KEYSIZE</code></pre><h2>DESCRIPTION</h2>
<p>Generate a new RSA keypair of <i>KEYSIZE</i> bits.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>--pubout=</b><i>PUBOUT</i></dt> 
<dd>output filename for the public key. the public key is not saved if this option is not present. you can use <b>py3rsa-priv2pub</b> to create the public key file later.</dd> 
<dt><b>-o </b><i>OUT</i>, <b>--out=</b><i>OUT</i></dt> 
<dd>output filename for the private key. the key is written to stdout if this option is not present.</dd> 
<dt><b>--form=</b><i>FORM</i></dt> 
<dd>key format of the private and public keys - default PEM</dd>
</dl> <h2>AUTHOR</h2>
<p><b>py3rsa-keygen</b> was written by Sybren A. Stuvel &lt;sybren AT stuvel.eu&gt;.</p>
