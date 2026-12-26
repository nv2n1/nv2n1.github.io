---
title: "fcdirsave(3)"
name: "fcdirsave"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdirsave/"
description: "FcDirSave – DEPRECATED: formerly used to save a directory cache"
---

<p>FcDirSave – DEPRECATED: formerly used to save a directory cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcDirSave (FcFontSet *set, FcStrSet *dirs, const FcChar8 *dir);</code></pre><h2>DESCRIPTION</h2>
<p>This function now does nothing aside from returning FcFalse. It used to creates the per-directory cache file for <i>dir</i> and populates it with the fonts in <i>set</i> and subdirectories in <i>dirs</i>. All of this functionality is now automatically managed by FcDirCacheLoad and FcDirCacheRead.</p>
