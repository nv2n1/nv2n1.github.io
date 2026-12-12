---
title: "snd_soc_add_platform(9)"
name: "snd_soc_add_platform"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_add_platform/"
description: "snd_soc_add_platform - Add a platform to the ASoC core"
---

snd_soc_add_platform - Add a platform to the ASoC core

<h2>Synopsis</h2>

<pre><code>int snd_soc_add_platform(struct device *dev, struct snd_soc_platform *platform, const struct snd_soc_platform_driver *platform_drv);</code></pre>

<h2>Arguments</h2>

<i>dev</i>
<dl><dd>The parent device for the platform</dd></dl>
 

 <i>platform</i>
<dl><dd>The platform to add</dd></dl>
 

 <i>platform_drv</i>
<dl><dd>The driver for the platform</dd></dl>

<h2>Copyright</h2>


