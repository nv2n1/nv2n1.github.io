---
title: "snd_soc_dapm_info_pin_switch(9)"
name: "snd_soc_dapm_info_pin_switch"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_dapm_info_pin_switch/"
description: "snd_soc_dapm_info_pin_switch - Info for a pin switch"
---

snd_soc_dapm_info_pin_switch - Info for a pin switch

<h2>Synopsis</h2>

<pre><code>int snd_soc_dapm_info_pin_switch(struct snd_kcontrol *kcontrol, struct snd_ctl_elem_info *uinfo);</code></pre>

<h2>Arguments</h2>

<i>kcontrol</i>
<dl><dd>mixer control</dd></dl>
 

 <i>uinfo</i>
<dl><dd>control element information</dd></dl>

<h2>Description</h2>

Callback to provide information about a pin switch control.

<h2>Copyright</h2>


