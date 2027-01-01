---
title: "jose-jwk-gen(1)"
name: "jose-jwk-gen"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwk-gen/"
description: "jose-jwk-gen – Creates a random JWK for each input JWK template"
---

<p>jose-jwk-gen – Creates a random JWK for each input JWK template</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwk gen -i JWK [-o JWK]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwk gen</b> command generates a key from one or more JWK(Set) templates. If a single template is given as input, a single JWK will be output. However, if multiple templates are given as input, a single JWKSet will be output containing all the keys.</p>
<p>The best way to generate a key is to specify the algorithm it will be used with in the &quot;alg&quot; property of the JWK template. This method should be preferred since, when generating from an algorithm, an appropriate &quot;key_ops&quot; parameter will be emitted automatically. Further, having a JWK with the algorithm already specified will assist algorithm inference when encrypting or signing.</p>
<p>Alternatively, you can generate a key by specifying its key type (&quot;kty&quot;) JWK property, along with the required type-specific generation parameter. See the examples below for how to do this for each key type. If the type-specific generation parameter is non-standard (for example: &quot;bytes&quot; and &quot;bits&quot;), it will be removed excluded from the output.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWK(Set) template from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWK(Set) template from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWK(Set) template from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWK(Set) to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWK(Set) to standard input</p>

<p>•<b>-s</b>, <b>--set</b> : Always output a JWKSet</p> <h2>EXAMPLES</h2>
<p>Generate three keys, each targeting a different algorithm:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;HS256&quot;}' -o oct.jwk
$ jose jwk gen -i '{&quot;alg&quot;:&quot;RS256&quot;}' -o rsa.jwk
$ jose jwk gen -i '{&quot;alg&quot;:&quot;ES256&quot;}' -o ec.jwk</pre> <p>Generate three keys using key parameters rather than algorithms:</p>
 <pre>$ jose jwk gen -i '{&quot;kty&quot;:&quot;oct&quot;,&quot;bytes&quot;:32}' -o oct.jwk
$ jose jwk gen -i '{&quot;kty&quot;:&quot;RSA&quot;,&quot;bits&quot;:4096}' -o rsa.jwk
$ jose jwk gen -i '{&quot;kty&quot;:&quot;EC&quot;,&quot;crv&quot;:&quot;P-256&quot;}' -o ec.jwk</pre> <p>Create multiple keys at once using a JWKSet template:</p>
 <pre>$ jose jwk gen \
  -i '{&quot;keys&quot;:[{&quot;alg&quot;:&quot;HS256&quot;},{&quot;alg&quot;:&quot;ES256&quot;}]}' \
  -o keys.jwkset</pre> <p>Create multiple keys at once using multiple JWK templates:</p>
 <pre>$ jose jwk gen \
  -i '{&quot;alg&quot;:&quot;HS256&quot;}' \
  -i '{&quot;alg&quot;:&quot;ES256&quot;}' \
  -o keys.jwkset</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-alg</b><i>(1)</i><b> &lt;jose-alg.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-dec</b><i>(1)</i><b> &lt;jose-jwe-dec.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-enc</b><i>(1)</i><b> &lt;jose-jwe-enc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-exc</b><i>(1)</i><b> &lt;jose-jwk-exc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-pub</b><i>(1)</i><b> &lt;jose-jwk-pub.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-thp</b><i>(1)</i><b> &lt;jose-jwk-thp.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-use</b><i>(1)</i><b> &lt;jose-jwk-use.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-sig</b><i>(1)</i><b> &lt;jose-jws-sig.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-ver</b><i>(1)</i><b> &lt;jose-jws-ver.1.adoc&gt;,</b></p>
