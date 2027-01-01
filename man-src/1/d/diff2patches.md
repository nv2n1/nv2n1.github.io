---
title: "diff2patches(1)"
name: "diff2patches"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diff2patches/"
description: "diff2patches – Extract non-debian/ patches from .diff.gz files"
---

<p>diff2patches – Extract non-debian/ patches from .diff.gz files</p> <h2>SYNTAX</h2>
<p><b>diff2patches </b><i>filename</i><b></b> <br/> <b>diff2patches --help</b>|<b>--version</b></p> <h2>DESCRIPTION</h2>
<p>Extracts patches from .diff.gz which apply to files outside the “debian/” directory scope. A patch is created for each modified file. Each patch is named according to the path of the modified file, with “/” replaced by “___”, and an extension of “.patch”.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b></b><i>filename</i><b></b></dt> 
<dd>Extract patches from <b></b><i>filename</i><b></b> which apply outside the “debian/” directory.</dd> 
<dt><b>--help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>debian/control</i></dt> 
<dd>Existence of this file is tested before any patch is extracted.</dd> 
<dt><i>debian/</i></dt> 
 
<dt><i>debian/patches/</i></dt> 
<dd>Patches are extracted to one of these directories. “debian/patches/” is preferred, if it exists. If <i>DEB_PATCHES</i> is present in the environment, it will override this behavior (see “ENVIRONMENT VARIABLES” section below).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DEB_PATCHES</b></dt> 
<dd>When defined and points to an existing directory, patches are extracted in that directory and not under “debian/” nor “debian/patches/”.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-combinediff/">combinediff</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Raphael Geissert &lt;atomo64@gmail.com&gt;</p>
