---
title: "fcconfigfileinfoiterget(3)"
name: "fcconfigfileinfoiterget"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigfileinfoiterget/"
description: "FcConfigFileInfoIterGet – Obtain the configuration file information"
---

<p>FcConfigFileInfoIterGet – Obtain the configuration file information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigFileInfoIterGet (FcConfig *config, FcConfigFileInfoIter *iter, FcChar8 **name, FcChar8 **description, FcBool *enabled);</code></pre><h2>DESCRIPTION</h2>
<p>Obtain the filename, the description and the flag whether it is enabled or not for 'iter' where points to current configuration file information. If the iterator is invalid, FcFalse is returned.</p>
<p>This function isn't MT-safe. <b>FcConfigReference</b> must be called before using <b>FcConfigFileInfoIterInit</b> and then <b>FcConfigDestroy</b> when the relevant values are no longer referenced.</p> <h2>SINCE</h2>
<p>version 2.12.91</p>
