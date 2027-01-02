---
title: "seeded-in-ubuntu(1)"
name: "seeded-in-ubuntu"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seeded-in-ubuntu/"
description: "seeded-in-ubuntu – Determine whether a package is safe to upload during a freeze"
---

<p>seeded-in-ubuntu – Determine whether a package is safe to upload during a freeze</p>
 <h2>SYNOPSIS</h2>
<pre><code>seeded-in-ubuntu [options] package...</code></pre><h2>DESCRIPTION</h2>
<p>Lists all the current daily images containing the specified packages. Or whether the package is part of the supported seed.</p>
<p>If it isn't on an image, it should be safe to upload. During the final freeze, one should avoid packages in the supported seed too.</p>
<p>An index of the current manifests is downloaded from UbuntuWire.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--binary</b></dt> 
<dd>The packages specified are binary packages. This is faster than source packages, as otherwise we must query LP to determine the binary packages that every specified source package builds.</dd> 
<dt><b>-u</b> <i>URL</i>, <b>--data-url</b>=<i>URL</i></dt> 
<dd>URL for index of seeded packages. Default: UbuntuWire's service at <b>http://qa.ubuntuwire.org/ubuntu-seeded-packages/seeded.json.gz</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit  </dd>
</dl> <h2>EXAMPLES</h2>
<p>All the images that contain unity:</p>
<dl> 
 
<dd> <pre><b>seeded-in-ubuntu -b unity</b></pre>  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>seeded-in-ubuntu</b> and this manpage were written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the ISC License.</p>
