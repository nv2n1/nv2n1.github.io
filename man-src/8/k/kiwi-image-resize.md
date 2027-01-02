---
title: "kiwi::image::resize(8)"
name: "kiwi-image-resize"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-image-resize/"
description: "kiwi::image::resize – Resize disk images to new geometry"
---

<p>kiwi::image::resize – Resize disk images to new geometry</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng image resize -h | --help
kiwi-ng image resize --target-dir=&lt;directory&gt; --size=&lt;size&gt;
    [--root=&lt;directory&gt;]
kiwi-ng image resize help</code></pre><h2>DESCRIPTION</h2>
<p>For disk-based images, this allows you to resize the image to a new disk geometry. The additional space is free and not in use by the image. The OEM boot code in KIWI NG offers a resizing procedure that can be used to make use of the additional free space. For OEM image builds, it is advisable to run the resizing operation.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--root<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The path to the root directory. If not specified, kiwi searches for the root directory in <b>build/image-root</b> under the specified target directory.</dd> 
<dt><b>--size<b>=</b></b><i><b>&lt;size&gt;</b></i></dt> 
<dd>The new size of the image. The value is either a size in bytes, or it can be specified with m (MB) or g (GB). Example: 20g</dd> 
<dt><b>--target-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The directory containing the kiwi build results.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>
