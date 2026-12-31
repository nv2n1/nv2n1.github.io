---
title: "mrminitialize(3)"
name: "mrminitialize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrminitialize/"
description: "MrmInitialize – Prepares an application to use MRM widget-fetching facilities \"MrmInitialize\" \"uil functions\" \"MrmInitialize\""
---

<p><b>MrmInitialize</b> – Prepares an application to use MRM widget-fetching facilities &quot;MrmInitialize&quot; &quot;uil functions&quot; &quot;MrmInitialize&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>void MrmInitialize(void)</code></pre><p>"MRM function" "MrmInitialize" "MrmInitialize" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmInitialize</b> function must be called to prepare an application to use MRM widget-fetching facilities. You must call this function prior to fetching a widget. However, it is good programming practice to call <b>MrmInitialize</b> prior to performing any MRM operations.</p>
<p><b>MrmInitialize</b> initializes &quot;MrmInitialize&quot; &quot;description&quot; the internal data structures that MRM needs to successfully perform type conversion on arguments and to successfully access widget creation facilities. An application must call <b>MrmInitialize</b> before it uses other MRM functions.</p>
