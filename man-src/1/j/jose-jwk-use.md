---
title: "jose-jwk-use(1)"
name: "jose-jwk-use"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwk-use/"
description: "jose-jwk-use – Validates a key for the specified use(s)"
---

<p>jose-jwk-use – Validates a key for the specified use(s)</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwk use -i JWK [-a] [-r] -u OP</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwk use</b> command validates one or more JWK(Set) inputs for a given set of usages. This will be validated against the &quot;use&quot; and &quot;key_ops&quot; properties of each JWK.</p>
<p>By default, if a JWK has no restrictions an operation will be allowed. However, by specifying the <b>-r</b> option you can ensure that a JWK will not be allowed unless it explicitly permits the option.</p>
<p>In normal operation, <b>jose jwk use</b> will fail if any of the JWKs do not validate. However, if the <b>-o</b> option is used <b>jose jwk use</b> will instead write a JWK(Set) containing all of the input keys that validate. If no JWKs validate, the command will fail.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWK(Set) from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWK(Set) standard input</p>

<p>•<b>-u</b> sign, <b>--use</b>=sign : Validate the key for signing</p>

<p>•<b>-u</b> verify, <b>--use</b>=verify : Validate the key for verifying</p>

<p>•<b>-u</b> encrypt, <b>--use</b>=encrypt : Validate the key for encrypting</p>

<p>•<b>-u</b> decrypt, <b>--use</b>=decrypt : Validate the key for decrypting</p>

<p>•<b>-u</b> wrapKey, <b>--use</b>=wrapKey : Validate the key for wrapping</p>

<p>•<b>-u</b> unwrapKey, <b>--use</b>=unwrapKey : Validate the key for unwrapping</p>

<p>•<b>-u</b> deriveKey, <b>--use</b>=deriveKey : Validate the key for deriving keys</p>

<p>•<b>-u</b> deriveBits, <b>--use</b>=deriveBits : Validate the key for deriving bits</p>

<p>•<b>-a</b>, <b>--all</b> : Succeeds only if all operations are allowed</p>

<p>•<b>-r</b>, <b>--required</b> : Operations must be explicitly allowed</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Filter keys to FILE as JWK(Set)</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Filter keys to standard output as JWK(Set)</p>

<p>•<b>-s</b>, <b>--set</b> : Always output a JWKSet</p> <h2>EXAMPLES</h2>
<p>Examples of both success and failure from a private and public key:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ES256&quot;}' -o prv.jwk
$ jose jwk pub -i prv.jwk -o pub.jwk
$ jose jwk use -i prv.jwk -u sign
$ echo $?
0
$ jose jwk use -i pub.jwk -u sign
$ echo $?
1</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jwk-gen</b><i>(1)</i><b> &lt;jose-jwk-gen.1.adoc&gt;</b></p>
