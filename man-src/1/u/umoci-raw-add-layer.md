---
title: "umoci-raw-add-layer(1)"
name: "umoci-raw-add-layer"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-raw-add-layer/"
description: "umoci raw add-layer – add a layer archive verbatim to an image"
---

<p>Aleksa Sarai SEPTEMBER 2018</p> <h2>NAME</h2>
<p>umoci raw add-layer - add a layer archive verbatim to an image</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci raw add-layer --image=image [--tag=tag] [--compress=compression-type] [--no-history] [--history.comment=comment] [--history.created_by=created_by] [--history.author=author] [--history-created=date] new-layer.tar</code></pre><h2>DESCRIPTION</h2>
<p>Adds the uncompressed layer archive referenced by <i>new-layer.tar</i> verbatim to the image. Note that since this is done verbatim, no changes are made to the layer and thus any OCI-specific <b>tar</b> extensions (such as <b>.wh.</b> whiteout files) will be included unmodified. Use of this command is therefore only recommended for expert users, and more novice users should look at <b>umoci-repack</b>(1) to create their layers.</p>

<p>At the moment, <b>umoci raw add-layer</b> only supports appending layers to the end of the image layer list.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The source tag to use as the base of the image containing the new layer. <br/> <i>image</i> must be a path to a valid OCI image and <i>tag</i> must be a valid tag in <br/> the image. If <i>tag</i> is not provided it defaults to &quot;latest&quot;.</p>

<p><b>--tag</b>=<i>tag</i> <br/> The destination tag to use for the newly created image. <i>tag</i> must be a valid <br/> tag in the image. If <i>tag</i> is not provided it defaults to the <i>tag</i> specified <br/> in <b>--image</b> (overwriting it).</p>

<p><b>--compress</b>=<i>compression-type</i> <br/> Specify the compression type to use when creating a new layer. Supported <br/> compression types are <i>none</i>, <i>gzip</i>, and <i>zstd</i>. <b>umoci-unpack</b>(1) <br/> transparently supports all compression methods you can specify with <br/> <b>--compress</b>.</p>
<p> <br/> The special value <i>auto</i> will cause <b>umoci</b>(1) to auto-select the most <br/> appropriate compression algorithm based on what previous layers are <br/> compressed with (it will try to use the most recent layer's compression <br/> algorithm which it supports). Note that <i>auto</i> will never select <i>none</i> <br/> compression automatically, as not compressing <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archives is really <br/> not advisable.</p>
<p> <br/> If no <i>compression-type</i> is provided, it defaults to <i>auto</i>.</p>

<p><b>--no-history</b> <br/> Causes no history entry to be added for this operation. <b>This is not</b> <br/> <b> recommended for use with umoci-raw-add-layer(1), since it results in the</b> <br/> <b> history not including all of the image layers -- and thus will cause</b> <br/> <b> confusion with tools that look at image history.</b></p>

<p><b>--history.comment</b>=<i>comment</i> <br/> Comment for the history entry corresponding to this modification of the image <br/> If unspecified, <b>umoci</b>(1) will generate an implementation-dependent value.</p>

<p><b>--history.created_by</b>=<i>created_by</i> <br/> CreatedBy entry for the history entry corresponding to this modification of <br/> the image. If unspecified, <b>umoci</b>(1) will generate an <br/> implementation-dependent value.</p>

<p><b>--history.author</b>=<i>author</i> <br/> Author value for the history entry corresponding to this modification of the <br/> image. If unspecified, this value will be the image's author value <b>after</b> <br/> any modifications were made by this call of <b>umoci-config</b>(1).</p>

<p><b>--history-created</b>=<i>date</i> <br/> Creation date for the history entry corresponding to this modifications of <br/> the image. This must be an ISO8601 formatted timestamp (see <b><a href="/docs/linux/man/1-date/">date</a></b>(1)). If <br/> unspecified, the current time is used.</p>

 <h2>EXAMPLE</h2>
<p>The following takes an existing diff directory, creates a new archive from it and then inserts it into an existing image. Note that the new archive is <i>not</i> compressed (<b>umoci</b> will compress the archive for you).</p>

<pre>% tar cfC diff-layer.tar diff/ .
% umoci raw add-layer --image oci:foo diff-layer.tar
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-repack</b>(1)</p>
