---
title: "chvgpio(4)"
name: "chvgpio"
section: "4"
letter: "c"
url: "/docs/linux/man/4-chvgpio/"
description: "chvgpio – Intel Cherry View SoC GPIO controller"
---

<p><code>chvgpio</code> – Intel Cherry View SoC GPIO controller</p> <h2>SYNOPSIS</h2>
<pre><code>device gpio
device chvgpio</code></pre><h2>DESCRIPTION</h2>
<p><code>chvgpio</code> supports the GPIO controller that can be found in Intel's Cherry View SoC family.</p>
<p>The Cherry View SoC has 5 banks of GPIO pins, NORTH, EAST, SOUTHEAST, SOUTHWEST and VIRTUAL. All but VIRTUAL are exposed to userland as /dev/gpiocN, where N is 0-3. Pins in each bank are pre-named to match names in the Intel® Atom™ Z8000 Processor Series Vol 2</p> <h2>SEE ALSO</h2>
<p>gpio(3), gpio(4), gpioctl(8)</p>
<p><cite>Intel® Atom™ Z8000 Processor Series Vol 1.</cite></p>
<p><cite>Intel® Atom™ Z8000 Processor Series Vol 2.</cite></p> <h2>HISTORY</h2>
<p>The <code>chvgpio</code> manual page first appeared in FreeBSD 12.</p> <h2>AUTHORS</h2>
<p>This driver and man page were written by Tom Jones &lt;<a href="mailto:tj@enoti.me">tj@enoti.me</a>&gt;.</p>
