---
title: "jose-jws-ver(1)"
name: "jose-jws-ver"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jws-ver/"
description: "jose-jws-ver – Verifies a JWS using the supplied JWKs"
---

<p>jose-jws-ver – Verifies a JWS using the supplied JWKs</p> <h2>SYNOPSIS</h2>
<pre><code>jose jws ver -i JWS [-I PAY] -k JWK [-a] [-O PAY]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jws ver</b> command verifies a signature over a payload using one or more JWKs. When specifying more than one JWK (<b>-k</b>), the program will succeed when any of the provided JWKs successfully verify a signature. Alternatively, if the <b>-a</b> option is given, the program will succeed only when all JWKs successfully verify a signature.</p>
<p>If the JWS is a detached JWS, meaning that the payload is stored in binary form external to the JWS itself, the payload can be loaded using the <b>-I</b> parameter.</p>
<p>Please note that, when specifying the <b>-O</b> option to output the payload, the payload is output whether or not the signature validates. Therefore, you must check the return value of the command before trusting the data.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWS from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWS from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWS from standard input</p>

<p>•<b>-I</b> <i>FILE</i>, <b>--detached</b>=<i>FILE</i> : Read decoded payload from FILE</p>

<p>•<b>-I</b> -, <b>--detached</b>=- : Read decoded payload from standard input</p>

<p>•<b>-k</b> <i>FILE</i>, <b>--key</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-k</b> -, <b>--key</b>=- : Read JWK(Set) from standard input</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--detach</b>=<i>FILE</i> : Decode payload to FILE</p>

<p>•<b>-O</b> -, <b>--detach</b>=- : Decode payload to standard output</p>

<p>•<b>-a</b>, <b>--all</b> : Ensure the JWS validates with all keys</p> <h2>EXAMPLES</h2>
<p>Verify a regular JWS and output the payload:</p>
 <pre>$ jose jws ver -i msg.jws -k key.jwk -O msg.txt</pre> <p>Verify a detached JWS without outputting the payload:</p>
 <pre>$ jose jws ver -i msg.jws -I msg.txt -k key.jwk</pre> <p>Ensure that a JWS is signed with all specified keys:</p>
 <pre>$ jose jws ver -i msg.jws -k ec.jwk -k rsa.jwk -a</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jws-fmt</b><i>(1)</i><b> &lt;jose-jws-fmt.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-sig</b><i>(1)</i><b> &lt;jose-jws-sig.1.adoc&gt;</b></p>
