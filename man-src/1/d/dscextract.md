---
title: "dscextract(1)"
name: "dscextract"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dscextract/"
description: "dscextract – extract a single file from a Debian source package"
---

<p>dscextract – extract a single file from a Debian source package</p> <h2>SYNOPSIS</h2>
<pre><code>dscextract [options] dscfile file</code></pre><h2>DESCRIPTION</h2>
<p><b>dscextract</b> reads a single file from a Debian source package. The idea is to only look into <i>.diff.gz</i> files (source format 1.0) or <i>.debian.tar.gz/bz2</i> files (source format 3.0) where possible, hence avoiding to unpack large tarballs. It is most useful for files in the <i>debian/</i> subdirectory.</p>
<p><i>file</i> is relative to the first level directory contained in the package, i.e. with the first component stripped.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-f</b></b></dt> 
<dd>&quot;Fast&quot; mode. For source format 1.0, avoid to fall back scanning the <i>.orig.tar.gz</i> file if <i>file</i> was not found in the <i>.diff.gz</i>. (For 3.0 packages, it is assumed that <i>debian/*</i> are exactly the contents of <i>debian.tar.gz/bz2</i>.)</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd><i>file</i> was extracted.</dd> 
<dt>1</dt> 
<dd><i>file</i> was not found in the source package.</dd> 
<dt>2</dt> 
<dd>An error occurred, like <i>dscfile</i> was not found.</dd>
</dl> <h2>EXAMPLE</h2>
<p>dscextract dds_2.1.1+ddd105-2.dsc debian/watch || test $? = 1</p> <h2>AUTHOR</h2>
<p><b>dscextract</b> was written by Christoph Berg &lt;myon@debian.org&gt;.</p>
