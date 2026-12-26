---
title: "fcconfigfileinfoiternext(3)"
name: "fcconfigfileinfoiternext"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigfileinfoiternext/"
description: "FcConfigFileInfoIterNext – Set the iterator to point to the next list"
---

<p>FcConfigFileInfoIterNext – Set the iterator to point to the next list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigFileInfoIterNext (FcConfig *config, FcConfigFileInfoIter *iter);</code></pre><h2>DESCRIPTION</h2>
<p>Set 'iter' to point to the next node in the config file information list. If there is no next node, FcFalse is returned.</p>
<p>This function isn't MT-safe. <b>FcConfigReference</b> must be called before using <b>FcConfigFileInfoIterInit</b> and then <b>FcConfigDestroy</b> when the relevant values are no longer referenced.</p> <h2>SINCE</h2>
<p>version 2.12.91</p>
