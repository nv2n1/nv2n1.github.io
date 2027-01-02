---
title: "umoci-tag(1)"
name: "umoci-tag"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-tag/"
description: "umoci tag – Create tags in OCI images"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci tag - Create tags in OCI images</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci tag --image=image[:tag] new-tag</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new tag that is a copy of <i>tag</i> with the name <i>new-tag</i>. If <i>new-tag</i> already exists, it will be replaced. The original <i>tag</i> will be unchanged.</p>

 <h2>OPTIONS</h2>
<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The source OCI image tag to create a copy of. <i>image</i> must be a path to a <br/> valid OCI image and <i>tag</i> must be a valid tag in the image. If <i>tag</i> is not <br/> provided it defaults to &quot;latest&quot;.</p>

 <h2>EXAMPLE</h2>
<p>The following swaps two image tags in an OCI image.</p>

<pre>% umoci tag --image image:to-change new
% umoci tag --image image:latest to-change
% umoci tag --image image:new latest
% umoci rm --image image:new
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-remove</b>(1)</p>
