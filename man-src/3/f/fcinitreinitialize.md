---
title: "fcinitreinitialize(3)"
name: "fcinitreinitialize"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcinitreinitialize/"
description: "FcInitReinitialize – re-initialize library"
---

<p>FcInitReinitialize – re-initialize library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcInitReinitialize (void);</code></pre><h2>DESCRIPTION</h2>
<p>Forces the default configuration file to be reloaded and resets the default configuration. Returns FcFalse if the configuration cannot be reloaded (due to configuration file errors, allocation failures or other issues) and leaves the existing configuration unchanged. Otherwise returns FcTrue.</p>
