---
title: "umoci-remove(1)"
name: "umoci-remove"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-remove/"
description: "umoci remove – Removes tags from OCI images"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci remove - Removes tags from OCI images</p>

 <h2>SYNOPSIS</h2>
<p>umoci remove --image=image[:tag]</p><p>umoci rm --image=image[:tag]</p><h2>DESCRIPTION</h2>
<p>Removes the given tag from the OCI image. The relevant blobs are <b>not</b> removed -- in order to remove all unused blobs see <b>umoci-gc</b>(1).</p>

 <h2>OPTIONS</h2>
<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The source OCI image tag to remove. <i>image</i> must be a path to a valid OCI <br/> image and <i>tag</i> must be a valid tag name (<b>umoci-remove</b>(1) does not return <br/> an error if the tag did not exist). If <i>tag</i> is not provided it defaults to <br/> &quot;latest&quot;.</p>

 <h2>EXAMPLE</h2>
<p>The following creates a copy of a tag and then deletes the original.</p>

<pre>% umoci tag --image image:tag new-tag
% umoci rm --image image:tag
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-tag</b>(1), <b>umoci-gc</b>(1)</p>
