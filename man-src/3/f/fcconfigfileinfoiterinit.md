---
title: "fcconfigfileinfoiterinit(3)"
name: "fcconfigfileinfoiterinit"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigfileinfoiterinit/"
description: "FcConfigFileInfoIterInit – Initialize the iterator"
---

<p>FcConfigFileInfoIterInit – Initialize the iterator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcConfigFileInfoIterInit (FcConfig *config, FcConfigFileInfoIter *iter);</code></pre><h2>DESCRIPTION</h2>
<p>Initialize 'iter' with the first iterator in the config file information list.</p>
<p>The config file information list is stored in numerical order for filenames i.e. how fontconfig actually read them.</p>
<p>This function isn't MT-safe. <b>FcConfigReference</b> must be called before using this and then <b>FcConfigDestroy</b> when the relevant values are no longer referenced.</p> <h2>SINCE</h2>
<p>version 2.12.91</p>
