---
title: "jose-b64-dec(1)"
name: "jose-b64-dec"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-b64-dec/"
description: "jose-b64-dec – Decodes URL-safe Base64 data to binary"
---

<p>jose-b64-dec – Decodes URL-safe Base64 data to binary</p> <h2>SYNOPSIS</h2>
<pre><code>jose b64 dec -i B64 [-O BIN]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose b64 dec</b> command decodes URL-safe Base64 data to binary format.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>FILE</i>, <b>--base64</b>=<i>FILE</i> : Read Base64 (URL-safe) data from FILE</p>

<p>•<b>-i</b> -, <b>--base64</b>=- : Read Base64 (URL-safe) data from standard input</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--binary</b>=<i>FILE</i> : Write binary data to FILE</p>

<p>•<b>-O</b> -, <b>--binary</b>=- : Write binary data to standard output</p> <h2>EXAMPLES</h2>
<p>Decode a simple message:</p>
 <pre>$ echo SGVsbG8sIFdvcmxkCg | jose b64 dec -i-
Hello, World</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-b64-enc</b><i>(1)</i><b> &lt;jose-b64-enc.1.adoc&gt;</b></p>
