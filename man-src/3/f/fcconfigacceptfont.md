---
title: "FcConfigAcceptFont(3)"
name: "fcconfigacceptfont"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigacceptfont/"
description: "FcConfigAcceptFont – Test whether the given pattern matches deny list"
---

<p>FcConfigAcceptFont – Test whether the given pattern matches deny list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigAcceptFont (FcConfig *config, FcPattern *pat);</code></pre><h2>DESCRIPTION</h2>
<p>fontconfig has the deny list which is built against &lt;rejectfont&gt; directive in configuration file. This function tries to match 'pat' with them and return FcFalse if 'pat' is rejected, otherwise FcTrue.</p> <h2>SINCE</h2>
<p>version 2.15.1</p>
