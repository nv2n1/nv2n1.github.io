---
title: "py3rsa-priv2pub(1)"
name: "py3rsa-priv2pub"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py3rsa-priv2pub/"
description: "py3rsa-priv2pub – read a private key and output the corresponding public key"
---

<p><b>py3rsa-priv2pub</b> - read a private key and output the corresponding public key</p> <h2>SYNOPSIS</h2>
<pre><code>py3rsa-priv2pub [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Read a private key and output the corresponding public key. Both private and public key use the format described in PKCS#1 v1.5</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-i </b><i>INFILENAME</i>, <b>--input=</b><i>INFILENAME</i></dt> 
<dd>input filename. Read from stdin if not specified</dd> 
<dt><b>-i </b><i>OUTFILENAME</i>, <b>--output=</b><i>OUTFILENAME</i></dt> 
<dd>output filename. write to stdout of not specified</dd> 
<dt><b>--inform=</b><i>INFORM</i></dt> 
<dd>key format of input - default PEM</dd> 
<dt><b>--outform=</b><i>OUTFORM</i></dt> 
<dd>key format of output - default PEM</dd>
</dl> <h2>AUTHOR</h2>
<p><b>py3rsa-priv2pub</b> was written by Sybren A. Stuvel &lt;sybren AT stuvel.eu&gt;.</p>
