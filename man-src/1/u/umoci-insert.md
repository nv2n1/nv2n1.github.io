---
title: "umoci-insert(1)"
name: "umoci-insert"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-insert/"
description: "umoci insert – insert content into an OCI image"
---

<p>Aleksa Sarai SEPTEMBER 2018</p> <h2>NAME</h2>
<p>umoci insert - insert content into an OCI image</p>

 <h2>SYNOPSIS</h2>
<p>umoci insert --image=image[:tag] [--tag=new-tag] [--compress=compression-type] [--opaque] [--rootless] [--uid-map=value] [--uid-map=value] [--no-history] [--history.comment=comment] [--history.created_by=created_by] [--history.author=author] [--history-created=date] source target</p><p>umoci insert [options] --whiteout target</p><h2>DESCRIPTION</h2>
<p>In the first form, insert the contents of <i>source</i> into the OCI image given by <b>--image</b> -- <b>overwriting it unless you specify --tag</b>. This is done by creating a new layer containing just the contents of <i>source</i> with a name of <i>target</i>. <i>source</i> can be either a file or directory, and in the latter case it will be recursed. If <b>--opaque</b> is specified then any paths below <i>target</i> in the previous image layers (assuming <i>target</i> is a directory) will be removed.</p>

<p>In the second form, inserts a &quot;deletion entry&quot; into the OCI image for <i>target</i> inside the image. This is done by inserting a layer containing just a whiteout entry for the given path.</p>

<p>Note that this command works by creating a new layer, so this should not be used to remove (or replace) secrets from an already-built image. See <b>umoci-config</b>(1) and <b>--config.volume</b> for how to achieve this correctly by not creating image layers with secrets in the first place.</p>

<p>If <b>--no-history</b> was not specified, a history entry is appended to the tagged OCI image for this change (with the various <b>--history.</b> flags controlling the values used). To view the history, see <b>umoci-stat</b>(1).</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The source and destination tag for the insertion of <i>file</i> at <i>path</i> inside <br/> the container image. <i>image</i> must be a path to a valid OCI image and <i>tag</i> <br/> must be a valid tag in the image. If <i>tag</i> is not provided it defaults to <br/> &quot;latest&quot;.</p>

<p><b>--tag</b>=<i>new-tag</i> <br/> Tag name for the modified image, if unspecified then the original tag <br/> provided to <b>--image</b> will be clobbered.</p>

<p><b>--compress</b>=<i>compression-type</i> <br/> Specify the compression type to use when creating a new layer. Supported <br/> compression types are <i>none</i>, <i>gzip</i>, and <i>zstd</i>. <b>umoci-unpack</b>(1) <br/> transparently supports all compression methods you can specify with <br/> <b>--compress</b>.</p>
<p> <br/> The special value <i>auto</i> will cause <b>umoci</b>(1) to auto-select the most <br/> appropriate compression algorithm based on what previous layers are <br/> compressed with (it will try to use the most recent layer's compression <br/> algorithm which it supports). Note that <i>auto</i> will never select <i>none</i> <br/> compression automatically, as not compressing <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archives is really <br/> not advisable.</p>
<p> <br/> If no <i>compression-type</i> is provided, it defaults to <i>auto</i>.</p>

<p><b>--opaque</b> <br/> (Assuming <i>target</i> is a directory.) Add an opaque whiteout entry for <i>target</i> <br/> so that any child path of <i>target</i> in previous layers is masked by the new <br/> entry for <i>target</i>, which will just contain the contents of <i>source</i>. This <br/> allows for the complete replacement of a directory, as opposed to the merging <br/> of directory entries.</p>

<p><b>--whiteout</b> <br/> Add a deletion entry for <i>target</i>, so that it is not present in future <br/> extractions of the image.</p>

<p><b>--rootless</b> <br/> Enable rootless insertion support. This allows for <b>umoci-insert</b>(1) to be <br/> used as an unprivileged user. Use of this flag implies <b>--uid-map=0:$(id</b> <br/> <b> -u):1</b> and <b>--gid-map=0:$(id -g):1</b>, as well as enabling several features <br/> to fake parts of the recursion process in an attempt to generate an <br/> as-close-as-possible clone of the filesystem for insertion.</p>

<p><b>--uid-map</b>=<i>value</i> <br/> Specifies a UID mapping to use when inserting files. This is used in a <br/> similar fashion to <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7), and is of the form <br/> <b>container:host[:size]</b>.</p>

<p><b>--gid-map</b>=<i>value</i> <br/> Specifies a GID mapping to use when inserting files. This is used in a <br/> similar fashion to <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7), and is of the form <br/> <b>container:host[:size]</b>.</p>

<p><b>--no-history</b> <br/> Causes no history entry to be added for this operation. <b>This is not</b> <br/> <b> recommended for use with umoci-insert(1), since it results in the history not</b> <br/> <b> including all of the image layers -- and thus will cause confusion with tools</b> <br/> <b> that look at image history.</b></p>

<p><b>--history.comment</b>=<i>comment</i> <br/> Comment for the history entry corresponding to this modification of the image <br/> If unspecified, <b>umoci</b>(1) will generate an implementation-dependent value.</p>

<p><b>--history.created_by</b>=<i>created_by</i> <br/> CreatedBy entry for the history entry corresponding to this modification of <br/> the image. If unspecified, <b>umoci</b>(1) will generate an <br/> implementation-dependent value.</p>

<p><b>--history.author</b>=<i>author</i> <br/> Author value for the history entry corresponding to this modification of the <br/> image. If unspecified, this value will be the image's author value <b>after</b> <br/> any modifications were made by this call of <b>umoci-config</b>(1).</p>

<p><b>--history-created</b>=<i>date</i> <br/> Creation date for the history entry corresponding to this modifications of <br/> the image. This must be an ISO8601 formatted timestamp (see <b><a href="/docs/linux/man/1-date/">date</a></b>(1)). If <br/> unspecified, the current time is used.</p>

 <h2>EXAMPLE</h2>
<p>The following inserts a file <b>mybinary</b> into the path <b>/usr/bin/mybinary</b> and a directory <b>myconfigdir</b> into the path <b>/etc/myconfigdir</b>. It should be noted that if <b>/etc/myconfigdir</b> already exists in the image, the contents of the two directories are merged (with the newer layer taking precedence).</p>

<pre>% umoci insert --image oci:foo mybinary /usr/bin/mybinary
% umoci insert --image oci:foo myconfigdir /etc/myconfigdir
</pre>

<p>And in these examples we delete <b>/usr/bin/mybinary</b> and replace the entirety of <b>/etc</b> with <b>myetcdir</b> (such that none of the old <b>/etc</b> entries will be present on <b>umoci-unpack</b>(1)).</p>

<pre>% umoci insert --image oci:foo --whiteout /usr/bin/mybinary
% umoci insert --image oci:foo --opaque myetcdir /etc
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-repack</b>(1), <b>umoci-raw-add-layer</b>(1)</p>
