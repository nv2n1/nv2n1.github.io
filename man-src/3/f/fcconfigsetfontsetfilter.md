---
title: "FcConfigSetFontSetFilter(3)"
name: "fcconfigsetfontsetfilter"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigsetfontsetfilter/"
description: "FcConfigSetFontSetFilter – Set a predicate function to filter fontsets"
---

<p>FcConfigSetFontSetFilter – Set a predicate function to filter fontsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcConfig * FcConfigSetFontSetFilter (FcConfig *config, FcFilterFontSetFunc filter_func, FcDestroyFunc destroy_data_func, void *user_data);</code></pre><h2>DESCRIPTION</h2>
<p>Sets <i>filter_func</i> as a predicate function and filter out fontsets in <i>config</i> as desired. <i>filter_func</i> will be called with a font pattern and <i>user_data</i> only when loading caches. When <i>config</i> is going to be destroyed, <i>user_data</i> will be destroyed through <i>destroy_data_func</i> if it is set.</p> <h2>SINCE</h2>
<p>version 2.16.0</p>
