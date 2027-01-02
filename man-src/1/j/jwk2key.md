---
title: "jwk2key(1)"
name: "jwk2key"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jwk2key/"
description: "jwk2key – Export JSON Web Keys to PKCS8"
---

<p><b>jwk2key</b> - Export JSON Web Keys to PKCS8</p> <h2>SYNOPSIS</h2>
<pre><code>jwk2key [options] &lt;FILE&gt; [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>jwk2key</b> Takes JSON Web Key files and exports each key to a PKCS8 PEM file</p>
<p>This program will parse a JSON Web Key or Set and write out the individual files to DIR (by default `<b>.</b>'). Output directory must exist. You should make sure the permissions on the output directory are such that they cannot be accessed by others.</p>
<p>JWK files must be listed after any options. A <b>-</b> will be interpreted as <i>stdin</i>.</p>
<p>All <i>RSA</i> key types will be written as plain <i>RSA</i> keys, including <i>RSASSA-PSS</i> keys, unless it has a <i>PS256</i>, <i>PS384</i>, or <i>PS512</i> <b>alg</b> attribute.</p>
<p>All keys are written in PKCS8 PEM format, except key type <i>OCT</i>, which is written as a binary file (.bin extension).</p>
<p>By default, existing files will not be overwritten. If you use the <b>--retry</b> option, an attempt will be made to add -1 to the file name, up to -9, in an attempt to create the file.</p>
<p>Output file naming is based on (hopefully) unique characteristics, including:</p>
<dl> 
<dt>•</dt> 
<dd><b>Key type</b> E.g. <b>rsa</b>, <b>ec</b>, etc.</dd> 
<dt>•</dt> 
<dd><b>Bits</b> in the key. E.g. 2048 for an <i>RSA</i> key, or 384 for an <i>EC</i> key.</dd> 
<dt>•</dt> 
<dd><b>Private</b> vs <b>Public</b>. Public keys will have <b>_pub</b> added to the end of the filename (before the extension).</dd> 
<dt>•</dt> 
<dd>Most importantly, the <b>kid</b> attribute, which is supposed to be unique.</dd>
</dl> <h3>Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show common options and quit.</dd> 
<dt><b>-r</b>, <b>--retry</b></dt> 
<dd>Retry if output file exists.</dd> 
<dt><b>-d</b> <i>DIR</i>, <b>--dir</b>=<i>DIR</i></dt> 
<dd>Directory to write key files to (default is `<b>.</b>').</dd>
</dl> <h2>BUGS</h2>
<p>See GitHub Issues: <a href="https://github.com/benmcollins/libjwt/issues">https://github.com/benmcollins/libjwt/issues</a></p> <h2>AUTHOR</h2>
<p><b>jwk2key</b> written by Ben Collins <a href="mailto:bcollins@libjwt.io">bcollins@libjwt.io</a>.</p> <h2>SEE ALSO</h2>
<p><b>jwt-verify(1)</b>, <b>jwt-generate(1)</b>, <b>key2jwk(1)</b></p>
