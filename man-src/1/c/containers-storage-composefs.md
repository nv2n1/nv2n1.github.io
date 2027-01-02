---
title: "containers-storage-composefs(1)"
name: "containers-storage-composefs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-composefs/"
description: "containers-storage-composefs – Information about composefs and containers/storage"
---

<p>containers-storage-composefs – Information about composefs and containers/storage</p>
 <h2>DESCRIPTION</h2>
<p>To enable composefs at a baseline requires the following configuration in <b>containers-storage.conf</b>:</p>

<pre>[storage.options.overlay]
use_composefs = &quot;true&quot;
</pre>

<p>This value must be a &quot;string bool&quot;, it cannot be a native TOML boolean.</p>

<p>However at the current time, composefs requires zstd:chunked images, so first you must be sure that zstd:chunked is enabled. For more, see zstd:chunked ⟨containers-storage-zstd-chunked.md⟩.</p>

<p>Additionally, not many images are in zstd:chunked format. In order to bridge this gap, <b>convert_images = &quot;true&quot;</b> can be specified which does a dynamic conversion; this adds latency to image pulls.</p>

<p>Putting these things together, the following is required (in addition to the above config).</p>

<pre>[storage.options.pull_options]
convert_images = &quot;true&quot;
</pre>

<p>This value must be a &quot;string bool&quot;, it cannot be a native TOML boolean.</p>
 <h2>IMPLEMENTATION</h2>
<p>As is implied by the setting <b>use_composefs = &quot;true&quot;</b>, currently composefs is implemented as an &quot;option&quot; for the <b>overlay</b> driver. Some file formats remain unchanged and are inherited from the overlay driver, even when composefs is in use. The primary differences are enumerated below.</p>

<p>The <b>diff/</b> directory for each layer is no longer a plain unpacking of the tarball, but becomes an &quot;object hash directory&quot;, where each filename is the sha256 of its contents. This <b>diff/</b> directory is the backing store for a <b>composefs-data/composefs.blob</b> created for each layer which is the composefs &quot;superblock&quot; containing all the non-regular-file content (i.e. metadata) from the tarball.</p>

<p>As with <b>zstd:chunked</b>, existing layers are scanned for matching objects, and reused (via hardlink or reflink as configured) if objects with a matching &quot;full sha256&quot; are found.</p>

<p>There is currently no support for enforced integrity with composefs; an attempt is made to enable fsverity for the backing files and the composefs file, but it is not an error if unsupported. There is as of yet no defined mechanism to verify the fsverity digest of the composefs block before mounting; some work on that is ongoing.</p>

<p>In order to mount a layer (or a full image, with all of its dependencies), any layer that has a composefs blob is mounted and included in the &quot;final&quot; overlayfs stack. This is optional - any layers that are not in &quot;composefs format&quot; but in the &quot;default overlay&quot; (unpacked) format will be reused as is.</p>
 <h2>BUGS</h2>
<p>https://github.com/containers/storage/issues?q=is%3Aissue+is%3Aopen+label%3Aarea%2Fcomposefs</p>
 <h2>FOOTNOTES</h2>
<p>The Containers Storage project is committed to inclusivity, a core value of open source. The <b>master</b> and <b>slave</b> mount propagation terminology is used in this repository. This language is problematic and divisive, and should be changed. However, these terms are currently used within the Linux kernel and must be used as-is at this time. When the kernel maintainers rectify this usage, Containers Storage will follow suit immediately.</p>
