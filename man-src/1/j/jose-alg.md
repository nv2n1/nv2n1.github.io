---
title: "jose-alg(1)"
name: "jose-alg"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-alg/"
description: "jose-alg – Lists all supported algorithms"
---

<p>jose-alg – Lists all supported algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>jose alg [-k KIND]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose alg</b> command lists the algorithms supported by all <b>jose</b> commands.</p>
<p>Since <b>jose</b> supports different kinds of algorithms (encryption, signing, hashing, etc.), you can limit the kinds of algorithms you would like to see using the <b>-k</b> option (which can be specified multiple times). For a list of the different kinds of algorithms, use the <b>-k ?</b> option. If the <b>-k</b> option is not used, all algorithms, regardless of their kind, will be listed.</p> <h2>OPTIONS</h2>
<p>•<b>-k</b> <i>KIND</i>, <b>--kind</b>=<i>KIND</i> : Restrict algorithm list to a certain kind</p>

<p>•<b>-k</b> ?, <b>--kind</b>=? : List valid algorithm kinds</p> <h2>EXAMPLES</h2>
<p>List all encryption algorithms:</p>
 <pre>$ jose alg -k encr
A128CBC-HS256
A128GCM
A192CBC-HS384
A192GCM
A256CBC-HS512
A256GCM</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p>
