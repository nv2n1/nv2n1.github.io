---
title: "snd_soc_put_volsw_range(9)"
name: "snd_soc_put_volsw_range"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_put_volsw_range/"
description: "snd_soc_put_volsw_range - single mixer put value callback with range."
---

snd_soc_put_volsw_range - single mixer put value callback with range.

<h2>Synopsis</h2>

<pre><code>int snd_soc_put_volsw_range(struct snd_kcontrol *kcontrol, struct snd_ctl_elem_value *ucontrol);</code></pre>

<h2>Arguments</h2>

<i>kcontrol</i>
<dl><dd>mixer control</dd></dl>
 

 <i>ucontrol</i>
<dl><dd>control element information</dd></dl>

<h2>Description</h2>

Callback to set the value, within a range, for a single mixer control. 

 Returns 0 for success.

<h2>Copyright</h2>


