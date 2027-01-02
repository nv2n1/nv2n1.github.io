---
title: "umoci-init(1)"
name: "umoci-init"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-init/"
description: "umoci init – Create a new OCI image layout"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci init - Create a new OCI image layout</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci init --layout=image</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new OCI image layout. The new OCI image does not contain any new references or blobs, but those can be created through the use of <b>umoci-new</b>(1), <b>umoci-tag</b>(1), <b>umoci-repack</b>(1) and other similar commands.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--layout</b>=<i>image</i> <br/> The path where the OCI image layout will be created. The path must not exist <br/> already or <b>umoci-init</b>(1) will return an error.</p>

 <h2>EXAMPLE</h2>
<p>The following creates a brand new OCI image layout and then creates a blank tag for further manipulation with <b>umoci-repack</b>(1) and <b>umoci-config</b>(1).</p>

<pre>% umoci init --layout image
% umoci new --image image:tag
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-new</b>(1)</p>
