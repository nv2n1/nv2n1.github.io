---
title: "fcconfighome(3)"
name: "fcconfighome"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfighome/"
description: "FcConfigHome – return the current home directory."
---

<p>FcConfigHome – return the current home directory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcConfigHome (void);</code></pre><h2>DESCRIPTION</h2>
<p>Return the current user's home directory, if it is available, and if using it is enabled, and NULL otherwise. See also <b>FcConfigEnableHome</b>).</p>
