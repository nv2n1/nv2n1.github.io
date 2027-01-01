---
title: "jose-jwe-fmt(1)"
name: "jose-jwe-fmt"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwe-fmt/"
description: "jose-jwe-fmt – Converts a JWE between serialization formats"
---

<p>jose-jwe-fmt – Converts a JWE between serialization formats</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwe fmt -i JWE [-I CT] [-o JWE] [-O CT] [-c]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwe fmt</b> command converts a JWE into alternative serialization formats. For example, it can:</p>

<p>1.Attach ciphertext to a detached JWE.</p>

<p>2.Detach ciphertext from a JWE.</p>

<p>3.Convert JWE Compact Serialization to JWE JSON Serialization.</p>

<p>4.Convert JWE JSON Serialization to JWE Compact Serialization.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWE from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWE from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=-: Read JWE from standard input</p>

<p>•<b>-I</b> <i>FILE</i>, <b>--detached</b>=<i>FILE</i> : Read decoded ciphertext from FILE</p>

<p>•<b>-I</b> -, <b>--detached</b>=- : Read decoded ciphertext from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWE to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWE to stdout (default)</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--detach</b>=<i>FILE</i> : Detach ciphertext and decode to FILE</p>

<p>•<b>-O</b> -, <b>--detach</b>=- : Detach ciphertext and decode to standard output</p>

<p>•<b>-c</b>, <b>--compact</b> : Output JWE using compact serialization</p> <h2>EXAMPLES</h2>
<p>Attach ciphertext to a detached JWE and emit JWE Compact Serialization:</p>
 <pre>$ jose jwe fmt -i msg.jwe -I msg.ct -o compact.jwe -c</pre> <p>Detach ciphertext from a JWE:</p>
 <pre>$ jose jwe fmt -i msg.jwe -o detached.jwe -O detached.ct</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jwe-dec</b><i>(1)</i><b> &lt;jose-jwe-dec.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-enc</b><i>(1)</i><b> &lt;jose-jwe-enc.1.adoc&gt;</b></p>
