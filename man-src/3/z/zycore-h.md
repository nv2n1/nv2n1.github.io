---
title: "Zycore.h(3)"
name: "zycore-h"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zycore-h/"
description: "include/Zycore/Zycore.h"
---

<p>include/Zycore/Zycore.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Types.h&gt;</code></pre><h3>Macros</h3><pre><code>#define ZYCORE_VERSION 0x0001000500020000ULL
#define ZYCORE_VERSION_MAJOR(version)
#define ZYCORE_VERSION_MINOR(version)
#define ZYCORE_VERSION_PATCH(version)
#define ZYCORE_VERSION_BUILD(version)</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZyanU64 ZycoreGetVersion (void)</code></pre><h2>Detailed Description</h2>
<p>Master include file, including everything else.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYCORE_VERSION 0x0001000500020000ULL</h3>
<p>A macro that defines the zycore version.</p> <h3>#define ZYCORE_VERSION_BUILD( version)</h3>
<p><b>Value:</b></p>
<pre>(version &amp; 0x000000000000FFFF)</pre>

<p>Extracts the build-part of the zycore version.</p>

<p><b>Parameters</b></p>
<p><i>version</i> The zycore version value</p> <h3>#define ZYCORE_VERSION_MAJOR( version)</h3>
<p><b>Value:</b></p>
<pre>((version &amp; 0xFFFF000000000000) &gt;&gt; 48)</pre>

<p>Extracts the major-part of the zycore version.</p>

<p><b>Parameters</b></p>
<p><i>version</i> The zycore version value</p> <h3>#define ZYCORE_VERSION_MINOR( version)</h3>
<p><b>Value:</b></p>
<pre>((version &amp; 0x0000FFFF00000000) &gt;&gt; 32)</pre>

<p>Extracts the minor-part of the zycore version.</p>

<p><b>Parameters</b></p>
<p><i>version</i> The zycore version value</p> <h3>#define ZYCORE_VERSION_PATCH( version)</h3>
<p><b>Value:</b></p>
<pre>((version &amp; 0x00000000FFFF0000) &gt;&gt; 16)</pre>

<p>Extracts the patch-part of the zycore version.</p>

<p><b>Parameters</b></p>
<p><i>version</i> The zycore version value</p> <h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> ZyanU64 ZycoreGetVersion (void )</h3>
<p>Returns the zycore version.</p>

<p><b>Returns</b></p>
<p>The zycore version.</p>
<p>Use the macros provided in this file to extract the major, minor, patch and build part from the returned version value.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
