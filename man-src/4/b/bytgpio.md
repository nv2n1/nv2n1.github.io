---
title: "bytgpio(4)"
name: "bytgpio"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bytgpio/"
description: "bytgpio – Intel Bay Trail SoC GPIO controller"
---

<p><code>bytgpio</code> – Intel Bay Trail SoC GPIO controller</p> <h2>SYNOPSIS</h2>
<pre><code>device gpio
device bytgpio</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bytgpio</code> is a driver for GPIO controller that can be found in Intel's Bay Trail SoC family.</p>
<p>Bay Trail SoC has three banks of GPIO pins exposed to userland as /dev/gpiocN, where N is 0, 1, and 2. Pins in each bank are pre-named to match names on boards schematics: GPIO_S0_SCnn, GPIO_S0_NCnn, and GPIO_S5_nn.</p> <h2>SEE ALSO</h2>
<p>gpio(3), gpio(4), gpioctl(8)</p> <h2>HISTORY</h2>
<p>The <code>bytgpio</code> manual page first appeared in FreeBSD 11.1.</p> <h2>AUTHORS</h2>
<p>This driver and man page was written by Oleksandr Tymoshenko &lt;<a href="mailto:gonzo@FreeBSD.org">gonzo@FreeBSD.org</a>&gt;.</p>
