---
title: "snd_soc_dapm_sync(9)"
name: "snd_soc_dapm_sync"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_dapm_sync/"
description: "snd_soc_dapm_sync - scan and power dapm paths"
---

snd_soc_dapm_sync - scan and power dapm paths

<h2>Synopsis</h2>

<pre><code>int snd_soc_dapm_sync(struct snd_soc_dapm_context *dapm);</code></pre>

<h2>Arguments</h2>

<i>dapm</i>
<dl><dd>DAPM context</dd></dl>

<h2>Description</h2>

Walks all dapm audio paths and powers widgets according to their stream or path usage. 

 Returns 0 for success.

<h2>Copyright</h2>


