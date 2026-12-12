---
title: "snd_soc_add_platform_controls(9)"
name: "snd_soc_add_platform_controls"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_soc_add_platform_controls/"
description: "snd_soc_add_platform_controls - add an array of controls to a platform. Convenience function to add a list of controls."
---

snd_soc_add_platform_controls - add an array of controls to a platform. Convenience function to add a list of controls.

<h2>Synopsis</h2>

<pre><code>int snd_soc_add_platform_controls(struct snd_soc_platform *platform, const struct snd_kcontrol_new *controls, unsigned int num_controls);</code></pre>

<h2>Arguments</h2>

<i>platform</i>
<dl><dd>platform to add controls to</dd></dl>
 

 <i>controls</i>
<dl><dd>array of controls to add</dd></dl>
 

 <i>num_controls</i>
<dl><dd>number of elements in the array</dd></dl>

<h2>Description</h2>

Return 0 for success, else error.

<h2>Copyright</h2>


