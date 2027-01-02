---
title: "umoci-repack(1)"
name: "umoci-repack"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-repack/"
description: "umoci repack – Repacks an OCI runtime bundle into an image tag"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci repack - Repacks an OCI runtime bundle into an image tag</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci repack --image=image[:tag] [--compress=compression-type] [--no-history] [--history.comment=comment] [--history.created_by=created_by] [--history.author=author] [--history-created=date] [--refresh-bundle] bundle</code></pre><h2>DESCRIPTION</h2>
<p>Given a modified OCI bundle extracted with <b>umoci-unpack</b>(1) (at the given path <i>bundle</i>), <b>umoci-repack</b>(1) computes the filesystem delta for the OCI bundle's <i>rootfs</i>. The delta is used to generate a delta layer, which is then appended to the original image manifest (that was used as an argument to <b>umoci-unpack</b>(1)) and tagged as a new image tag. Between a call to <b>umoci-unpack</b>(1) and <b>umoci-repack</b>(1) users SHOULD NOT modify the OCI image in any way (specifically you MUST NOT use <b>umoci-gc</b>(1)).</p>

<p>All <b>--uid-map</b> and <b>--gid-map</b> settings are implied from the saved values specified in <b>umoci-unpack</b>(1), so they are not available for <b>umoci-repack</b>(1).</p>

<p>If <b>--no-history</b> was not specified, a history entry is appended to the tagged OCI image for this change (with the various <b>--history.</b> flags controlling the values used). To view the history, see <b>umoci-stat</b>(1).</p>

<p>Note that the original image tag (used with <b>umoci-unpack</b>(1)) will <b>not</b> be modified unless the target of <b>umoci-repack</b>(1) is the original image tag.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The destination tag for the repacked OCI image. <i>image</i> must be a path to a <br/> valid OCI image (and the same <i>image</i> used in <b>umoci-unpack</b>(1) to create <br/> the <i>bundle</i>) and <i>tag</i> must be a valid tag name. If another tag already has <br/> the same name as <i>tag</i> it will be overwritten. If <i>tag</i> is not provided it <br/> defaults to &quot;latest&quot;.</p>

<p><b>--compress</b>=<i>compression-type</i> <br/> Specify the compression type to use when creating a new layer. Supported <br/> compression types are <i>none</i>, <i>gzip</i>, and <i>zstd</i>. <b>umoci-unpack</b>(1) <br/> transparently supports all compression methods you can specify with <br/> <b>--compress</b>.</p>
<p> <br/> The special value <i>auto</i> will cause <b>umoci</b>(1) to auto-select the most <br/> appropriate compression algorithm based on what previous layers are <br/> compressed with (it will try to use the most recent layer's compression <br/> algorithm which it supports). Note that <i>auto</i> will never select <i>none</i> <br/> compression automatically, as not compressing <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archives is really <br/> not advisable.</p>
<p> <br/> If no <i>compression-type</i> is provided, it defaults to <i>auto</i>.</p>

<p><b>--no-history</b> <br/> Causes no history entry to be added for this operation. <b>This is not</b> <br/> <b> recommended for use with umoci-repack(1), since it results in the history not</b> <br/> <b> including all of the image layers -- and thus will cause confusion with tools</b> <br/> <b> that look at image history.</b></p>

<p><b>--history.comment</b>=<i>comment</i> <br/> Comment for the history entry corresponding to this modification of the image <br/> If unspecified, <b>umoci</b>(1) will generate an implementation-dependent value.</p>

<p><b>--history.created_by</b>=<i>created_by</i> <br/> CreatedBy entry for the history entry corresponding to this modification of <br/> the image. If unspecified, <b>umoci</b>(1) will generate an <br/> implementation-dependent value.</p>

<p><b>--history.author</b>=<i>author</i> <br/> Author value for the history entry corresponding to this modification of the <br/> image. If unspecified, this value will be the image's author value <b>after</b> <br/> any modifications were made by this call of <b>umoci-config</b>(1).</p>

<p><b>--history-created</b>=<i>date</i> <br/> Creation date for the history entry corresponding to this modifications of <br/> the image. This must be an ISO8601 formatted timestamp (see <b><a href="/docs/linux/man/1-date/">date</a></b>(1)). If <br/> unspecified, the current time is used.</p>

<p><b>--refresh-bundle</b> <br/> Whether to update the OCI bundle's metadata (i.e. mtree and umoci <br/> metadata) after repacking the image. If set, then the new state of <br/> the bundle should be equivalent to unpacking the new image tag.</p>

 <h2>EXAMPLE</h2>
<p>The following downloads an image from a <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1) registry using <b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1), unpacks it with <b>umoci-unpack</b>(1), modifies it and then repacks it.</p>

<pre>% skopeo copy docker://opensuse/amd64:42.2 oci:image:latest
# umoci unpack --image image bundle
# touch bundle/rootfs/a_new_file
# umoci repack --image image:new-42.2 bundle
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-unpack</b>(1)</p>
