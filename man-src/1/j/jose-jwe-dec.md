---
title: "jose-jwe-dec(1)"
name: "jose-jwe-dec"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwe-dec/"
description: "jose-jwe-dec – Decrypts a JWE using the supplied JWKs"
---

<p>jose-jwe-dec – Decrypts a JWE using the supplied JWKs</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwe dec -i JWE [-I CT] -k JWK [-p] [-O PT]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwe dec</b> command decrypts a JWE using one or more JWK (<b>-k</b>) or password (<b>-p</b>). Decryption succeeds if any key is able to perform decryption.</p>
<p>If the JWE is a detached JWE, meaning that the ciphertext is stored in binary form external to the JWE itself, the ciphertext can be loaded using the <b>-I</b> parameter.</p>
<p>Please note that, when specifying the <b>-O</b> option to output the plaintext, plaintext output begins before ciphertext validation. Therefore, you must check the return value of the command before using the data.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWE from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWE from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWE from standard input</p>

<p>•<b>-I</b> <i>FILE</i>, <b>--detached</b>=<i>FILE</i> : Read decoded ciphertext from FILE</p>

<p>•<b>-I</b> -, <b>--detached</b>=- : Read decoded ciphertext from standard input</p>

<p>•<b>-p</b>, <b>--password</b> : Prompt for a decryption password, if necessary</p>

<p>•<b>-k</b> <i>FILE</i>, <b>--key</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-k</b> -, <b>--key=-</b> : Read JWK(Set) from standard input</p>

<p>•<b>-O</b> <i>JSON</i>, <b>--detach</b>=<i>JSON</i> : Parse JWE from JSON</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--detach</b>=<i>FILE</i> : Read JWE from FILE</p>

<p>•<b>-O</b> -, <b>--detach</b>=- : Read JWE from standard input</p> <h2>EXAMPLES</h2>
<p>Decrypt a JWE with a JWK:</p>
 <pre>$ jose jwe dec -i msg.jwe -k rsa.key -O msg.txt</pre> <p>Decrypt a JWE with a password:</p>
 <pre>$ jose jwe dec -i msg.jwe -p -O msg.txt
Please enter decryption password:</pre> <p>Decrypt a JWE with either of two JWKs:</p>
 <pre>$ jose jwe dec -i msg.jwe -k ec.jwk -k rsa.jwk -O msg.txt</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jwe-enc</b><i>(1)</i><b> &lt;jose-jwe-enc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-fmt</b><i>(1)</i><b> &lt;jose-jwe-fmt.1.adoc&gt;</b></p>
