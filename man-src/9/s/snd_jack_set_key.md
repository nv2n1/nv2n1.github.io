---
title: "snd_jack_set_key(9)"
name: "snd_jack_set_key"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_jack_set_key/"
description: "snd_jack_set_key - Set a key mapping on a jack"
---

snd_jack_set_key - Set a key mapping on a jack

<h2>Synopsis</h2>

<pre><code>int snd_jack_set_key(struct snd_jack *jack, enum snd_jack_types type, int keytype);</code></pre>

<h2>Arguments</h2>

<i>jack</i>
<dl><dd>The jack to configure</dd></dl>
 

 <i>type</i>
<dl><dd>Jack report type for this key</dd></dl>
 

 <i>keytype</i>
<dl><dd>Input layer key type to be reported</dd></dl>

<h2>Description</h2>

Map a SND_JACK_BTN_ button type to an input layer key, allowing reporting of keys on accessories via the jack abstraction. If no mapping is provided but keys are enabled in the jack type then BTN_n numeric buttons will be reported. 

 If jacks are not reporting via the input API this call will have no effect. 

 Note that this is intended to be use by simple devices with small numbers of keys that can be reported. It is also possible to access the input device directly - devices with complex input capabilities on accessories should consider doing this rather than using this abstraction. 

 This function may only be called prior to registration of the jack.

<h2>Return</h2>

Zero if successful, or a negative error code on failure.

<h2>Copyright</h2>


