---
title: "jose-jwk-exc(1)"
name: "jose-jwk-exc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwk-exc/"
description: "jose-jwk-exc – Performs a key exchange using the two input keys"
---

<p>jose-jwk-exc – Performs a key exchange using the two input keys</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwk exc [-i JWK] -l JWK -r JWK [-o JWK]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwk exc</b> command performs a key exchange using the two input keys and provides the result of the exchange as output. The user can specify a JWK template as input and the specified properties will appear in the output JWK unmodified.</p>
<p>A key exchange requires two keys:</p>

<p>1.The local key, which usually contains private key material.</p>

<p>2.The remote key, which usually contains public key material.</p>
<p>The algorithm for the exchange is inferred from the inputs.</p>
<p>The <b>ECDH</b> algorithm performs a standard elliptic curve multiplication such that the public value of \p rem is multiplied by the private value of \p.</p>
<p>The <b>ECMR</b> algorithm has three modes of operation. Where the local key has a private key (the &quot;d&quot; property), it performs exactly like <b>ECDH</b>. If the local key does not have a private key and the remote key does have a private key, elliptic curve addition is performed on the two values. Otherwise, if neither the local key nor the remote key have a private key, the remote key is subtracted from the local key using elliptic curve subtraction. When using ECMR, be sure to validate the content of your inputs to avoid triggering the incorrect operation!</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWK template from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWK template from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWK template from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWK(Set) to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWK(Set) to standard input</p>

<p>•<b>-l</b> <i>FILE</i>, <b>--local</b>=<i>FILE</i> : Read local JWK from FILE</p>

<p>•<b>-l</b> -, <b>--local</b>=- : Read local JWK from standard input</p>

<p>•<b>-r</b> <i>FILE</i>, <b>--remote</b>=<i>FILE</i> : Read remote JWK from FILE</p>

<p>•<b>-r</b> -, <b>--remote</b>=- : Read remote JWK from standard input</p> <h2>EXAMPLES</h2>
<p>Perform a key exchange:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ECDH&quot;}' -o local.jwk
$ jose jwk gen -i '{&quot;alg&quot;:&quot;ECDH&quot;}' | jose jwk pub -i- -o remote.jwk
$ jose jwk exc -l local.jwk -r remote.jwk -o exchanged.jwk</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-alg</b><i>(1)</i><b> &lt;jose-alg.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-exc</b><i>(1)</i><b> &lt;jose-jwk-exc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-gen</b><i>(1)</i><b> &lt;jose-jwk-gen.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-pub</b><i>(1)</i><b> &lt;jose-jwk-pub.1.adoc&gt;</b></p>
