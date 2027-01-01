---
title: "jose-b64-enc(1)"
name: "jose-b64-enc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-b64-enc/"
description: "jose-b64-enc – Encodes binary data to URL-safe Base64"
---

<p>jose-b64-enc – Encodes binary data to URL-safe Base64</p> <h2>SYNOPSIS</h2>
<pre><code>jose b64 enc -I BIN [-o B64]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose b64 enc</b> command encodes binary data to URL-safe Base64 format.</p> <h2>OPTIONS</h2>
<p>•<b>-I</b> <i>FILE</i>, <b>--binary</b>=<i>FILE</i> : Read binary data from FILE</p>

<p>•<b>-I</b> -, <b>--binary</b>=- : Read binary data from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--base64</b>=<i>FILE</i> : Write Base64 (URL-safe) to FILE</p>

<p>•<b>-o</b> -, <b>--base64</b>=- : Write Base64 (URL-safe) to standard output</p> <h2>EXAMPLES</h2>
<p>Encode a simple message:</p>
 <pre>$ echo &quot;Hello, World&quot; | jose b64 enc -I-
SGVsbG8sIFdvcmxkCg</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-b64-dec</b><i>(1)</i><b> &lt;jose-b64-dec.1.adoc&gt;</b></p>
