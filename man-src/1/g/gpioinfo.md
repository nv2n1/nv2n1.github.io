---
title: "gpioinfo(1)"
name: "gpioinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpioinfo/"
description: "gpioinfo – libgpiod command-line utility"
---

<p>gpioinfo – libgpiod command-line utility</p> <h2>SYNOPSIS</h2>
<pre><code>gpioinfo [OPTIONS] [line]...</code></pre><h2>DESCRIPTION</h2>
<p>Print information about GPIO lines.</p>
<p>Lines are specified by name, or optionally by offset if the chip option is provided.</p>
<p>If no lines are specified then all lines are displayed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--by-name</b></dt> 
<dd>treat lines as names even if they would parse as an offset</dd> 
<dt><b>-c</b>, <b>--chip</b> &lt;chip&gt;</dt> 
<dd>restrict scope to a particular chip</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-s</b>, <b>--strict</b></dt> 
<dd>check all lines - don't assume line names are unique</dd> 
<dt><b>--unquoted</b></dt> 
<dd>don't quote line or consumer names</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Chips:</h3>
<dl> 
 
<dd>A GPIO chip may be identified by number, name, or path. e.g. '0', 'gpiochip0', and '/dev/gpiochip0' all refer to the same chip.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bartosz Golaszewski &lt;brgl@bgdev.pl&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: <br/> Bartosz Golaszewski &lt;brgl@bgdev.pl&gt; <br/> linux-gpio &lt;linux-gpio@vger.kernel.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017-2023 Bartosz Golaszewski License: GPL-2.0-or-later <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
