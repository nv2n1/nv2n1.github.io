---
title: "sunxi-pio(1)"
name: "sunxi-pio"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sunxi-pio/"
description: "sunxi-pio – manipulate PIO (GPIO and pinmux) on sunxi devices"
---

<p>sunxi-pio – manipulate PIO (GPIO and pinmux) on sunxi devices</p> <h2>SYNOPSIS</h2>
<pre><code>sunxi-pio -m|-i input [ -o output ] pin</code></pre><h2>DESCRIPTION</h2>
<p><b>sunxi-pio</b> manipulates PIO (GPIO and pinmux) on sunxi devices</p> <h2>OPTIONS</h2>
<p><b>-m</b></p>
<p>mmap - read pin state from system</p>
<p><b>-i</b></p>
<p>read pin state from file</p>
<p><b>-o</b></p>
<p>save pin state data to file</p>
<p><b>print</b></p>
<p>Show all pins</p>
<p><b>Pxx</b></p>
<p>Show pin</p>
<p><b>Pxx&lt;mode&gt;&lt;pull&gt;&lt;drive&gt;&lt;data&gt;</b></p>
<p>Configure pin</p>
<p><b>Pxx=data,drive</b></p>
<p>Configure GPIO output</p>
<p><b>Pxx*count</b></p>
<p>Oscillate GPIO output (mmap mode only)</p>
<p><b>Pxx?pull</b></p>
<p>Configure GPIO input</p>
<p><b>clean</b></p>
<p>Clean input pins</p>
 <h2>SEE ALSO</h2>
<p><a href="https://linux-sunxi.org/Sunxi-tools#sunxi-pio">https://linux-sunxi.org/Sunxi-tools#sunxi-pio</a></p> <h2>AUTHOR</h2>
<p>Ian Campbell &lt;ijc@debian.org&gt;</p>
