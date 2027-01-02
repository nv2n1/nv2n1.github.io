---
title: "containers-storage-zstd-chunked(1)"
name: "containers-storage-zstd-chunked"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-zstd-chunked/"
description: "containers-storage-zstd-chunked – Information about zstd:chunked"
---

<p>containers-storage-zstd-chunked – Information about zstd:chunked</p>
 <h2>DESCRIPTION</h2>
<p>The traditional format for container image layers is application/vnd.oci.image.layer.v1.tar+gzip ⟨https://github.com/opencontainers/image-spec/blob/main/layer.md#gzip-media-types⟩. More recently, the standard was augmented with zstd: application/vnd.oci.image.layer.v1.tar+zstd ⟨https://github.com/opencontainers/image-spec/blob/main/layer.md#zstd-media-types⟩ which is a more modern and efficient compression format.</p>

<p><b>zstd:chunked</b> is a variant of the <b>application/vnd.oci.image.layer.v1.tar+zstd</b> media type that uses zstd skippable frames ⟨https://github.com/facebook/zstd/blob/dev/doc/zstd_compression_format.md#skippable-frames⟩ to include additional metadata (especially a &quot;table of contents&quot;) that includes the SHA-256 and offsets of individual chunks of files. Additionally chunks are compressed separately. This allows a client to dynamically fetch only content which it doesn't already have using HTTP range requests.</p>

<p>At the time of this writing, support for this is enabled by default in the code.</p>

<p>You can explicitly enable or disable zstd:chunked with following changes to <b>containers-storage.conf</b>:</p>

<pre>[storage.options.pull_options]
enable_partial_images = &quot;true&quot; | &quot;false&quot;
</pre>

<p>Note that the value of this field must be a &quot;string bool&quot;, it cannot be a native TOML boolean.</p>
 <h2>IMPLEMENTATION</h2>
<p>Each layer has an associated &quot;big data&quot; key called <b>chunked-manifest-cache</b> that is a custom binary format suitable for mmap() that contains index metadata for each layer with the full sha256 digest of each file plus its &quot;chunks&quot; (as computed by <b>zstd:chunked</b>).</p>

<p>When any image is pulled all existing other layers are scanned using <b>chunked-manifest-cache</b> to see if they contain a file with a matching digest. If one is found, the other file is hardlinked if <b>use_hardlinks = &quot;true</b>&quot;, otherwise it is reflinked (if supported by the filesystem, or a full physical copy is made). There is a best-effort attempt to enable fsverity on the file if configured (see ⟨https://github.com/containers/storage/issues/2017⟩).</p>

<p>For more information, at the current time the file with the most information is pkg/chunked/internal/compression.go ⟨https://github.com/containers/storage/blob/39d469c34c96db67062e25954bc9d18f2bf6dae3/pkg/chunked/internal/compression.go⟩. The above is a permanent link for stability, but be sure to check to see if there are newer changes too.</p>
 <h2>STANDARDIZATION</h2>
<p>At the current time the format is not officially standardized or documented beyond the comments and code in the reference implementation.</p>
 <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>https://github.com/containers/storage/issues?q=is%3Aissue+label%3Aarea%2Fzstd%3Achunked+is%3Aopen  </dd>
</dl> <h2>FOOTNOTES</h2>
<p>The Containers Storage project is committed to inclusivity, a core value of open source. The <b>master</b> and <b>slave</b> mount propagation terminology is used in this repository. This language is problematic and divisive, and should be changed. However, these terms are currently used within the Linux kernel and must be used as-is at this time. When the kernel maintainers rectify this usage, Containers Storage will follow suit immediately.</p>
