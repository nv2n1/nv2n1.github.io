---
title: "snd_pcm_hw_constraint_ratdens(9)"
name: "snd_pcm_hw_constraint_ratdens"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_pcm_hw_constraint_ratdens/"
description: "snd_pcm_hw_constraint_ratdens - apply ratdens constraint to a parameter"
---

snd_pcm_hw_constraint_ratdens - apply ratdens constraint to a parameter

<h2>Synopsis</h2>

<pre><code>int snd_pcm_hw_constraint_ratdens(struct snd_pcm_runtime *runtime, unsigned int cond, snd_pcm_hw_param_t var, const struct snd_pcm_hw_constraint_ratdens *r);</code></pre>

<h2>Arguments</h2>

<i>runtime</i>
<dl><dd>PCM runtime instance</dd></dl>
 

 <i>cond</i>
<dl><dd>condition bits</dd></dl>
 

 <i>var</i>
<dl><dd>hw_params variable to apply the ratdens constraint</dd></dl>
 

 <i>r</i>
<dl><dd>struct snd_ratdens constriants</dd></dl>

<h2>Return</h2>

Zero if successful, or a negative error code on failure.

<h2>Copyright</h2>


