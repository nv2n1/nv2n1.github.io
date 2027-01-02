---
title: "kiwi::result::bundle(8)"
name: "kiwi-result-bundle"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-result-bundle/"
description: "kiwi::result::bundle – Bundle build results"
---

<p>kiwi::result::bundle – Bundle build results</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng result bundle -h | --help
kiwi-ng result bundle --target-dir=&lt;directory&gt; --id=&lt;bundle_id&gt; --bundle-dir=&lt;directory&gt;
    [--bundle-format=&lt;format&gt;]
    [--zsync-source=&lt;download_location&gt;]
    [--package-as-rpm]
    [--no-compress]
kiwi-ng result bundle help</code></pre><h2>DESCRIPTION</h2>
<p>Creates a result bundle from the image build in the specified target directory. Each resulting image contains the specified bundle identifier as part of its filename. Uncompressed image files are also compressed as an XZ archive. An SHA checksum is generated for each resulting image.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--bundle-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The directory containing the bundle results, compressed versions of image results, and SHA checksum files.</dd> 
<dt><b>--bundle-format<b>=</b></b><i><b>&lt;format&gt;</b></i></dt> 
<dd>Specifies the bundle format to create the bundle. If provided, this setting will overwrite an eventually provided <b>bundle_format</b> attribute from the main image description. The format string can contain placeholders for the following elements:</dd>
</dl> <ul> <li>%N : Image name</li> <li>%P : Concatenated profile name (_)</li> <li>%A : Architecture name</li> <li>%I : Bundle ID</li> <li>%T : Image build type name</li> <li>%M : Image Major version number</li> <li>%m : Image Minor version number</li> <li>%p : Image Patch version number</li> <li>%v : Image Version string</li>
</ul>
<dl> 
<dt><b>--id<b>=</b></b><i><b>&lt;bundle_id&gt;</b></i></dt> 
<dd>Bundle ID. It is a free-form text appended to the image version information as part of the resulting image filename.</dd> 
<dt><b>--target-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The directory containing the KIWI NG build results.</dd> 
<dt><b>--zsync-source<b>=</b></b><i><b>&lt;download_location&gt;</b></i></dt> 
<dd>The download location of the bundle file or files. Only relevant if <b>zsync</b> is used to sync the bundle.</dd>
</dl> <ul> <li>The zsync control file is created for the bundle files marked for compression.</li> <li>All files in a bundle must be stored in the same download location.</li>
</ul>
<dl> 
<dt><b>--package-as-rpm</b></dt> 
<dd>Create an RPM package containing the result files.</dd> 
<dt><b>--no-compress</b></dt> 
<dd>Do not compress the result image file(s). Note: Image files that were already produced as compressed variants stay compressed.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>
