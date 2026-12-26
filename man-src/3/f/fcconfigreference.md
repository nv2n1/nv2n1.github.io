---
title: "fcconfigreference(3)"
name: "fcconfigreference"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigreference/"
description: "FcConfigReference – Increment config reference count"
---

<p>FcConfigReference – Increment config reference count</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcConfig * FcConfigReference (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Add another reference to <i>config</i>. Configs are freed only when the reference count reaches zero. If <i>config</i> is NULL, the current configuration is used. In that case this function will be similar to FcConfigGetCurrent() except that it increments the reference count before returning and the user is responsible for destroying the configuration when not needed anymore.</p>
