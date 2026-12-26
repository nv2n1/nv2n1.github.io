---
title: "fcinit(3)"
name: "fcinit"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcinit/"
description: "FcInit – initialize fontconfig library"
---

<p>FcInit – initialize fontconfig library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcInit (void);</code></pre><h2>DESCRIPTION</h2>
<p>Loads the default configuration file and the fonts referenced therein and sets the default configuration to that result. Returns whether this process succeeded or not. If the default configuration has already been loaded, this routine does nothing and returns FcTrue.</p>
