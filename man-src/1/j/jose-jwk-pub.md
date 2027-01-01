---
title: "jose-jwk-pub(1)"
name: "jose-jwk-pub"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwk-pub/"
description: "jose-jwk-pub – Cleans private keys from a JWK"
---

<p>jose-jwk-pub – Cleans private keys from a JWK</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwk pub -i JWK [-o JWK]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwk pub</b> command removes all private key material from one or more JWK(Set) inputs. The output will contain only public key material.</p>
<p>If the JWK contains the &quot;key_ops&quot; property, it will be automatically adjusted to include only operations relevant to public keys.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWK(Set) from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWK(Set) from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWK(Set) to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWK(Set) to standard input</p>

<p>•<b>-s</b>, <b>--set</b> : Always output a JWKSet</p> <h2>EXAMPLES</h2>
<p>Clean private key material from a JWK:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ES256&quot;}' -o prv.jwk
$ cat prv.jwk
{&quot;alg&quot;:&quot;ES256&quot;,&quot;crv&quot;:&quot;P-256&quot;,&quot;key_ops&quot;:[&quot;sign&quot;,&quot;verify&quot;],&quot;kty&quot;:&quot;EC&quot;, ...}
$ jose jwk pub -i prv.jwk -o pub.jwk
$ cat pub.jwk
{&quot;alg&quot;:&quot;ES256&quot;,&quot;crv&quot;:&quot;P-256&quot;,&quot;key_ops&quot;:[&quot;verify&quot;],&quot;kty&quot;:&quot;EC&quot;, ...}</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-alg</b><i>(1)</i><b> &lt;jose-alg.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-enc</b><i>(1)</i><b> &lt;jose-jwe-enc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-exc</b><i>(1)</i><b> &lt;jose-jwk-exc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-gen</b><i>(1)</i><b> &lt;jose-jwk-gen.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-thp</b><i>(1)</i><b> &lt;jose-jwk-thp.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-use</b><i>(1)</i><b> &lt;jose-jwk-use.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-ver</b><i>(1)</i><b> &lt;jose-jws-ver.1.adoc&gt;</b></p>
