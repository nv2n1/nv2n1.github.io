---
title: "umoci-gc(1)"
name: "umoci-gc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-gc/"
description: "umoci gc – Garbage collects all unreferenced OCI image blobs"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci gc - Garbage collects all unreferenced OCI image blobs</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci gc --layout=image</code></pre><h2>DESCRIPTION</h2>
<p>Conduct a mark-and-sweep garbage collection of the provided OCI image, only retaining blobs which can be reached by a descriptor path from the root set of tags. All other blobs will be removed.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--layout</b>=<i>image</i> <br/> The OCI image layout to be garbage collected. <i>image</i> must be a path to a <br/> valid OCI image.</p>

 <h2>EXAMPLE</h2>
<p>The following deletes a tag from an OCI image and clean conducts a garbage collection in order to clean up the remaining unused blobs.</p>

<pre>% umoci rm --image image:sometag
% umoci gc --layout image
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-remove</b>(1)</p>
