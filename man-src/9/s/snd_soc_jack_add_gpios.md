---
title: "snd_soc_jack_add_gpios(9)"
name: "snd_soc_jack_add_gpios"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_jack_add_gpios/"
description: "snd_soc_jack_add_gpios - Associate GPIO pins with an ASoC jack"
---

snd_soc_jack_add_gpios - Associate GPIO pins with an ASoC jack

<h2>Synopsis</h2>

<pre><code>int snd_soc_jack_add_gpios(struct snd_soc_jack *jack, int count, struct snd_soc_jack_gpio *gpios);</code></pre>

<h2>Arguments</h2>

<i>jack</i>
<dl><dd>ASoC jack</dd></dl>
 

 <i>count</i>
<dl><dd>number of pins</dd></dl>
 

 <i>gpios</i>
<dl><dd>array of gpio pins</dd></dl>

<h2>Description</h2>

This function will request gpio, set data direction and request irq for each gpio in the array.

<h2>Copyright</h2>


