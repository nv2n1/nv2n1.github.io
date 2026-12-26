---
title: "fcconfiguptodate(3)"
name: "fcconfiguptodate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiguptodate/"
description: "FcConfigUptoDate – Check timestamps on config files"
---

<p>FcConfigUptoDate – Check timestamps on config files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigUptoDate (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Checks all of the files related to <i>config</i> and returns whether any of them has been modified since the configuration was created. If <i>config</i> is NULL, the current configuration is used.</p>
