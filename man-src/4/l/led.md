---
title: "led(4)"
name: "led"
section: "4"
letter: "l"
url: "/docs/linux/man/4-led/"
description: "led – API for manipulating LED's, lamps and other annunciators"
---

<p><code>led</code> – API for manipulating LED's, lamps and other annunciators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dev/led/led.h&gt;
typedef void led_t(void *priv, int onoff);
struct cdev *
led_create_state(led_t *func, void *priv, char const *name, int state);
struct cdev *
led_create(led_t *func, void *priv, char const *name);
void
led_destroy(struct cdev *);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>led</code> driver provides generic support for handling LEDs, lamps and other annunciators.</p>
<p>The hardware driver must supply a function to turn the annunciator on and off and the device <var>name</var> of the annunciator relative to /dev/led/. The <var>priv</var> argument is passed back to this on/off function and can be used however the hardware driver sees fit.</p>
<p>The lamp can be controlled by opening and writing ASCII strings to the /dev/led/bla device.</p>
<p>In the following, we will use this special notation to indicate the resulting output of the annunciator:</p>
 <dl> 
<dt><code>*</code></dt> 
<dd>The annunciator is on for 1/10th second.</dd> 
<dt><code>_</code></dt> 
<dd>The annunciator is off for 1/10th second.</dd>
</dl> <p>State can be set directly, and since the change happens immediately, it is possible to flash the annunciator with very short periods and synchronize it with program events. It should be noted that there is a non-trivial overhead, so this may not be usable for benchmarking or measuring short intervals.</p>
 <dl> 
<dt><code>0</code></dt> 
<dd>Turn the annunciator off immediately.</dd> 
<dt><code>1</code></dt> 
<dd>Turn the annunciator on immediately.</dd>
</dl> <p>Flashing can be set with a given period. The pattern continues endlessly.</p>
 <dl> 
<dt><code>f</code></dt> 
<dd>_*</dd> 
<dt><code>f1</code></dt> 
<dd>_*</dd> 
<dt><code>f2</code></dt> 
<dd>__**</dd> 
<dt><code>f3</code></dt> 
<dd>___***</dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> 
<dt><code>f9</code></dt> 
<dd>_________*********</dd>
</dl> <p>Three high-level commands are available:</p> <dl> 
<dt><code>d%d</code></dt> 
<dd>Numbers. Each digit is blinked out at 1/10th second, zero as ten pulses. Between digits a one second pause and after the last digit a two second pause after which the sequence is repeated.</dd> 
<dt><code>s%s</code></dt> 
<dd>String. This gives full control over the annunciator. Letters ‘<code>A</code>’ ... ‘<code>J</code>’ turn the annunciator on for from 1/10th to one full second. Letters ‘<code>a</code>’ ... ‘<code>j</code>’ turn the annunciator off for 1/10th to one full second. Letters ‘<code>u</code>’ and ‘<code>U</code>’ turn the annunciator off and on respectively when the next UTC second starts. Unless terminated with a ‘<code>.</code>’, the sequence is immediately repeated.</dd> 
<dt><code>m%s</code></dt> 
<dd>Morse.  <dl> 
<dt>‘<code>.</code>’</dt> 
<dd>becomes ‘<code>_*</code>’</dd> 
<dt>‘<code>-</code>’</dt> 
<dd>becomes ‘<code>_***</code>’</dd> 
<dt>‘<code> </code>’</dt> 
<dd>becomes ‘<code>__</code>’</dd> 
<dt>‘<code>\n</code>’</dt> 
<dd>becomes ‘<code>____</code>’</dd> </dl> </dd>
</dl> <p>The sequence is repeated after a one second pause.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/led/*</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>A ‘<code>d12</code>’ flashes the lamp</p>

<p><code>*__________*_*______________________________</code></p>
<p>A ‘<code>sAaAbBa</code>’ flashes</p>

<p><code>*_*__**_</code></p> <pre>/usr/bin/morse -l &quot;Soekris rocks&quot; &gt; /dev/led/error</pre> <h2>SEE ALSO</h2>
<p>morse(6)</p> <h2>HISTORY</h2>
<p>The <code>led</code> driver first appeared in FreeBSD 5.2.</p> <h2>AUTHORS</h2>
<p>This software was written by Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Sergey A. Osokin &lt;<a href="mailto:osa@FreeBSD.org">osa@FreeBSD.org</a>&gt; and Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;.</p>
