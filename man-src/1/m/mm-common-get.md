---
title: "mm-common-get(1)"
name: "mm-common-get"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mm-common-get/"
description: "mm-common-get – Copy files from mm-common to a C++ binding module that uses Meson"
---

<p>mm-common-get – Copy files from mm-common to a C++ binding module that uses Meson</p> <h2>SYNOPSIS</h2>
<pre><code>mm-common-get [OPTION]... BUILDSCRIPT-DIR DOCTOOL-DIR</code></pre><h2>DESCRIPTION</h2>
<p>Run <b>mm-common-get</b> to copy the <i>mm-common</i> build support files into the source tree of a C++ binding module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>forcefully replace existing files</dd> 
<dt><b>--help</b></dt> 
<dd>display a help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show version information and exit</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if OK, or 1 if an error occurred.</p> <h2>FILES</h2>
<p>The build support files currently copied by <b>mm-common-get</b> are listed below.</p>
<dl> 
<dt><b>Meson build scripts copied to </b><i>BUILDSCRIPT-DIR</i><b>:</b></dt> 

<dd><i>check-dllexport-usage.py</i></dd> 
 
<dd><i>dist-build-scripts.py</i></dd> 
 
<dd><i>dist-changelog.py</i></dd> 
 
<dd><i>doc-reference.py</i></dd> 
 
<dd><i>generate-binding.py</i></dd></dl>
<dl> 
<dt><b>Documentation utilities copied to </b><i>DOCTOOL-DIR</i><b>:</b></dt> 

<dd><i>doc_install.py</i></dd> 
 
<dd><i>doc_postprocess.py</i></dd> 
 
<dd><i>doxygen.css</i></dd> 
 
<dd><i>doxygen-extra.css</i></dd> 
 
<dd><i>tagfile-to-devhelp2.xsl</i></dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mm-common-prepare/">mm-common-prepare</a></b>(1)</p>
<p><i>/usr/share/doc/mm-common/README</i></p>
<p><i>/usr/share/doc/mm-common/skeletonmm.tar.xz or</i></p>
<p><i>/usr/share/doc/mm-common/skeletonmm.tar.gz</i></p>
