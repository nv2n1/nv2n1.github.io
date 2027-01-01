---
title: "jose-jwk-thp(1)"
name: "jose-jwk-thp"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwk-thp/"
description: "jose-jwk-thp – Calculates the JWK thumbprint"
---

<p>jose-jwk-thp – Calculates the JWK thumbprint</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwk thp -i JWK [-H ALG] [-o THP]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwk thp</b> command calculates the thumbprint of one or more JWKs.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWK(Set) from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWK(Set) standard input</p>

<p>•<b>-a</b> <i>ALG</i>, <b>--algorithm</b>=<i>ALG</i> : Use the specified hash algorithm (case sensitive)</p>

<p>•<b>-a</b> ?, <b>--algorithm</b>=? : List available hash algorithms</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write thumbprint(s) to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write thumbprint(s) to standard input</p>

<p>•<b>-f</b> <i>THP</i>, <b>--find</b>=<i>THP</i> : Search input keys for JWK with the given thumbprint</p> <h2>EXAMPLES</h2>
<p>Calculate the S1 thumbprint of a newly generated key:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ES256&quot;}' -a S1 | jose jwk thp -i-
BzmSH6W8a8LlbQ1mD0iBJdYj4x4</pre> <p>Calculate the S256 thumbprints of a JWKSet containing two keys:</p>
 <pre>$ jose jwk thp -i keys.jwkset -a S256
6HJwXEuRh8gAkTz4BodEvcEj_KXkgjc-7Qez3d4VNMs
jo_j_O5gqYpKcZKHPp3miTszAeV60MXHvdb_kkjjTWE</pre> <p>Find the input key with the given thumbprint:</p>
 <pre>$ jose jwk thp -i keys.jwkset -f HYRNOxxOOHap0amTONoy1bHnS5M -o key.jwk</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-alg</b><i>(1)</i><b> &lt;jose-alg.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-gen</b><i>(1)</i><b> &lt;jose-jwk-gen.1.adoc&gt;,</b></p>
