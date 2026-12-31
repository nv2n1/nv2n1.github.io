---
title: "mat_getlibraryversion(3)"
name: "mat_getlibraryversion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_getlibraryversion/"
description: "Mat_GetLibraryVersion – Gets the version of the matio library."
---

<p><code>Mat_GetLibraryVersion</code> – Gets the version of the matio library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
void
Mat_GetLibraryVersion(int *major, int *minor, int *release);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_GetLibraryVersion</code>() function returns the major, minor, and release version numbers of the library. These can be used to check that the version specified in the header by <code>MATIO_MAJOR_VERSION,</code> <code>MATIO_MINOR_VERSION,</code> and <code>MATIO_RELEASE_LEVEL</code> match the version on the library.</p>
