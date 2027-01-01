---
title: "jose-jws-fmt(1)"
name: "jose-jws-fmt"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jws-fmt/"
description: "jose-jws-fmt – Converts a JWS between serialization formats"
---

<p>jose-jws-fmt – Converts a JWS between serialization formats</p> <h2>SYNOPSIS</h2>
<pre><code>jose jws fmt -i JWS [-I PAY] [-o JWS] [-O PAY] [-c]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jws fmt</b> command converts a JWS into alternative serialization formats. For example, it can:</p>

<p>1.Attach payload to a detached JWS.</p>

<p>2.Detach payload from a JWS.</p>

<p>3.Convert JWS Compact Serialization to JWS JSON Serialization.</p>

<p>4.Convert JWS JSON Serialization to JWS Compact Serialization.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWS from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWS from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=-: Read JWS from standard input</p>

<p>•<b>-I</b> <i>FILE</i>, <b>--detached</b>=<i>FILE</i> : Read decoded payload from FILE</p>

<p>•<b>-I</b> -, <b>--detached</b>=- : Read decoded payload from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWS to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWS to stdout (default)</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--detach</b>=<i>FILE</i> : Detach payload and decode to FILE</p>

<p>•<b>-O</b> -, <b>--detach</b>=- : Detach payload and decode to standard output</p>

<p>•<b>-c</b>, <b>--compact</b> : Output JWS using compact serialization</p> <h2>EXAMPLES</h2>
<p>Attach payload to a detached JWS and emit JWS Compact Serialization:</p>
 <pre>$ jose jws fmt -i msg.jws -I msg.txt -o compact.jws -c</pre> <p>Detach payload from a JWS:</p>
 <pre>$ jose jws fmt -i msg.jws -o detached.jws -O msg.txt</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jws-sig</b><i>(1)</i><b> &lt;jose-jws-sig.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-ver</b><i>(1)</i><b> &lt;jose-jws-ver.1.adoc&gt;</b></p>
