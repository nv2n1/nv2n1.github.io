---
title: "gh-release-download(1)"
name: "gh-release-download"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-release-download/"
description: "gh-release-download – Download release assets"
---

<p>gh-release-download – Download release assets</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh release download [&lt;tag&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Download assets from a GitHub release.</p>

<p>Without an explicit tag name argument, assets are downloaded from the latest release in the project. In this case, <b>--pattern</b> or <b>--archive</b> is required.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--archive</b> <b>&lt;format&gt;</b></dt> 
<dd>Download the source code archive in the specified format (zip or tar.gz)  </dd> 
<dt><b>--clobber</b></dt> 
<dd>Overwrite existing files of the same name  </dd> 
<dt><b>-D</b>, <b>--dir</b> <b>&lt;directory&gt; (default &quot;.&quot;)</b></dt> 
<dd>The directory to download files into  </dd> 
<dt><b>-O</b>, <b>--output</b> <b>&lt;file&gt;</b></dt> 
<dd>The file to write a single asset to (use &quot;-&quot; to write to standard output)  </dd> 
<dt><b>-p</b>, <b>--pattern</b> <b>&lt;stringArray&gt;</b></dt> 
<dd>Download only assets that match a glob pattern  </dd> 
<dt><b>--skip-existing</b></dt> 
<dd>Skip downloading when files of the same name exist   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># download all assets from a specific release
$ gh release download v1.2.3
# download only Debian packages for the latest release
$ gh release download --pattern '*.deb'
# specify multiple file patterns
$ gh release download -p '*.deb' -p '*.rpm'
# download the archive of the source code for a release
$ gh release download v1.2.3 --archive=zip
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-release(1)</b></p>
