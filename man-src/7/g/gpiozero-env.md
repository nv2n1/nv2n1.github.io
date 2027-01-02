---
title: "gpiozero-env(7)"
name: "gpiozero-env"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gpiozero-env/"
description: "gpiozero-env – GPIO Zero environment vars"
---

<p>gpiozero-env – GPIO Zero environment vars</p>
<p>All utilities provided by GPIO Zero accept the following environment variables:</p> <dl> 
<dt><b>GPIOZERO_PIN_FACTORY</b></dt> 
<dd>The library to use when communicating with the GPIO pins. Defaults to attempting to load lgpio, then RPi.GPIO, then pigpio, and finally uses a native Python implementation. Valid values include &quot;lgpio&quot;, &quot;rpigpio&quot;, &quot;pigpio&quot;, &quot;native&quot;, and &quot;mock&quot;. The latter is most useful on non-Pi platforms as it emulates a Raspberry Pi model 3B (by default).</dd>
</dl><dl> 
<dt><b>PIGPIO_ADDR</b></dt> 
<dd>The hostname of the Raspberry Pi the pigpio library should attempt to connect to (if the pigpio pin factory is being used). Defaults to <b>localhost</b>.</dd>
</dl><dl> 
<dt><b>PIGPIO_PORT</b></dt> 
<dd>The port number the pigpio library should attempt to connect to (if the pigpio pin factory is being used). Defaults to <b>8888</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>pinout(1) &lt;https://manpages.debian.org/bookworm/pinout.1.en.html&gt;</b>, <b>pintest(1) &lt;https://manpages.debian.org/bookworm/pintest.1.en.html&gt;</b></p> <h2>Author</h2>
<p>Ben Nuttall</p> <h2>Copyright</h2>
<p>2015-2025 Ben Nuttall</p>
