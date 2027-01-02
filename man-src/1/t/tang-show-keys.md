---
title: "tang-show-keys(1)"
name: "tang-show-keys"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tang-show-keys/"
description: "tang-show-keys – Output signing key thumbprints"
---

<p>tang-show-keys – Output signing key thumbprints</p> <h2>SYNOPSIS</h2>
<pre><code>tang-show-keys [&lt;PORT&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>It is sometimes necessary to manually verify that a client has received the expected Tang advertisement.</p>
<p>The client will usually show the thumbprints of the signing keys in the advertisement it got, and this tool will show the thumbprints of the signing keys used by the Tang server on localhost. If these two sets of thumbprints agree, the client has the right advertisement and it is safe to let the client use it.</p>
<p>&lt;PORT&gt; is the port that the Tang server is listening on on localhost. It defaults to 80.</p>
<p>This program requires curl. It might be necessary to install that beforehand.</p> <h2>AUTHOR</h2>
<p>Marius Vollmer <i></i> &lt;marius.vollmer@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>tang</b><i>(8)</i><b> &lt;tang.8.adoc&gt;</b></p>
