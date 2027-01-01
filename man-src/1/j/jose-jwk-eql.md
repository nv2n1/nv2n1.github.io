---
title: "jose-jwk-eql(1)"
name: "jose-jwk-eql"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwk-eql/"
description: "jose-jwk-eql – Checks if two keys are equal"
---

<p>jose-jwk-eql – Checks if two keys are equal</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwk eql -i JWK -i JWK</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwk eql</b> command determines whether two keys are equal. It compares the same properties defined for use in a JWK thumbprint (RFC 7638). This means that optional metadata isn’t considered for comparison.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> JSON, <b>--input</b>=JSON : Parse JWK(Set) from JSON</p>

<p>•<b>-i</b> FILE, <b>--input</b>=FILE : Read JWK(Set) from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWK(Set) standard input</p> <h2>EXAMPLES</h2>
<p>Generate a key and modify optional metadata then test equality:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ES256&quot;}' -o key.jwk
$ jose fmt -j key.jwk -Od alg -o mod.jwk
$ jose jwk eql -i key.jwk -i mod.jwk
$ echo $?
0</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jwk-thp</b><i>(1)</i><b> &lt;jose-jwk-thp.1.adoc&gt;</b></p>
