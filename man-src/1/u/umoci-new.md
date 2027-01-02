---
title: "umoci-new(1)"
name: "umoci-new"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-new/"
description: "umoci new – Create a blank tag in an OCI image"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci new - Create a blank tag in an OCI image</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci new --image=image[:tag]</code></pre><h2>DESCRIPTION</h2>
<p>Create a blank tag in an OCI image. The created image's configuration and manifest are all set to <b>umoci</b>-defined default values, with no filesystem layer blobs added to the image.</p>

<p>Once a new image is created with <b>umoci-new</b>(1) you can directly use the image with <b>umoci-unpack</b>(1), <b>umoci-repack</b>(1), and <b>umoci-config</b>(1) to modify the new tagged image as you see fit. This allows you to create entirely new images from scratch, without needing a base image to start with.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The destination of the blank tag in the OCI image. <i>image</i> must be a path to <br/> a valid OCI image, and <i>tag</i> must be a valid tag name. If a tag already <br/> exists with the name <i>tag</i> it will be overwritten. If <i>tag</i> is not provided <br/> it defaults to &quot;latest&quot;.</p>

 <h2>EXAMPLE</h2>
<p>The following creates a brand new OCI image layout and then creates a blank tag for further manipulation with <b>umoci-repack</b>(1) and <b>umoci-config</b>(1).</p>

<pre>% umoci init --layout image
% umoci new --image image:tag
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-unpack</b>(1), <b>umoci-repack</b>(1), <b>umoci-config</b>(1)</p>
