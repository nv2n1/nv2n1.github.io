---
title: "snd_soc_dapm_put_enum_double(9)"
name: "snd_soc_dapm_put_enum_double"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_dapm_put_enum_double/"
description: "snd_soc_dapm_put_enum_double - dapm enumerated double mixer set callback"
---

snd_soc_dapm_put_enum_double - dapm enumerated double mixer set callback

<h2>Synopsis</h2>

<pre><code>int snd_soc_dapm_put_enum_double(struct snd_kcontrol *kcontrol, struct snd_ctl_elem_value *ucontrol);</code></pre>

<h2>Arguments</h2>

<i>kcontrol</i>
<dl><dd>mixer control</dd></dl>
 

 <i>ucontrol</i>
<dl><dd>control element information</dd></dl>

<h2>Description</h2>

Callback to set the value of a dapm enumerated double mixer control. 

 Returns 0 for success.

<h2>Copyright</h2>


