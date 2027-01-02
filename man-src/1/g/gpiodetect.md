---
title: "gpiodetect(1)"
name: "gpiodetect"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpiodetect/"
description: "gpiodetect – libgpiod command-line utility"
---

<p>gpiodetect – libgpiod command-line utility</p> <h2>SYNOPSIS</h2>
<pre><code>gpiodetect [OPTIONS] [chip]...</code></pre><h2>DESCRIPTION</h2>
<p>List GPIO chips, print their labels and number of GPIO lines.</p>
<p>Chips may be identified by number, name, or path. e.g. '0', 'gpiochip0', and '/dev/gpiochip0' all refer to the same chip.</p>
<p>If no chips are specified then all chips are listed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Bartosz Golaszewski &lt;brgl@bgdev.pl&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: <br/> Bartosz Golaszewski &lt;brgl@bgdev.pl&gt; <br/> linux-gpio &lt;linux-gpio@vger.kernel.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017-2023 Bartosz Golaszewski License: GPL-2.0-or-later <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
