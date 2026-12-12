---
title: "snd_pcm_hw_constraint_ratnums(9)"
name: "snd_pcm_hw_constraint_ratnums"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_pcm_hw_constraint_ratnums/"
description: "snd_pcm_hw_constraint_ratnums - apply ratnums constraint to a parameter"
---

snd_pcm_hw_constraint_ratnums - apply ratnums constraint to a parameter

<h2>Synopsis</h2>

<pre><code>int snd_pcm_hw_constraint_ratnums(struct snd_pcm_runtime *runtime, unsigned int cond, snd_pcm_hw_param_t var, const struct snd_pcm_hw_constraint_ratnums *r);</code></pre>

<h2>Arguments</h2>

<i>runtime</i>
<dl><dd>PCM runtime instance</dd></dl>
 

 <i>cond</i>
<dl><dd>condition bits</dd></dl>
 

 <i>var</i>
<dl><dd>hw_params variable to apply the ratnums constraint</dd></dl>
 

 <i>r</i>
<dl><dd>struct snd_ratnums constriants</dd></dl>

<h2>Return</h2>

Zero if successful, or a negative error code on failure.

<h2>Copyright</h2>


