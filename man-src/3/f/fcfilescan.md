---
title: "fcfilescan(3)"
name: "fcfilescan"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfilescan/"
description: "FcFileScan – scan a font file"
---

<p>FcFileScan – scan a font file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcFileScan (FcFontSet *set, FcStrSet *dirs, FcFileCache *cache, FcBlanks *blanks, const FcChar8 *file, FcBool force);</code></pre><h2>DESCRIPTION</h2>
<p>Scans a single file and adds all fonts found to <i>set</i>. If <i>force</i> is FcTrue, then the file is scanned even if associated information is found in <i>cache</i>. If <i>file</i> is a directory, it is added to <i>dirs</i>. Whether fonts are found depends on fontconfig policy as well as the current configuration. Internally, fontconfig will ignore BDF and PCF fonts which are not in Unicode (or the effectively equivalent ISO Latin-1) encoding as those are not usable by Unicode-based applications. The configuration can ignore fonts based on filename or contents of the font file itself. Returns FcFalse if any of the fonts cannot be added (due to allocation failure). Otherwise returns FcTrue.</p>
