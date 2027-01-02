---
title: "gpioget(1)"
name: "gpioget"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpioget/"
description: "gpioget – libgpiod command-line utility"
---

<p>gpioget – libgpiod command-line utility</p> <h2>SYNOPSIS</h2>
<pre><code>gpioget [OPTIONS] &lt;line&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Read values of GPIO lines.</p>
<p>Lines are specified by name, or optionally by offset if the chip option is provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--as-is</b></dt> 
<dd>leave the line direction unchanged, not forced to input</dd> 
<dt><b>-b</b>, <b>--bias</b> &lt;bias&gt;</dt> 
<dd>specify the line bias Possible values: 'pull-down', 'pull-up', 'disabled'. (default is to leave bias unchanged)</dd> 
<dt><b>--by-name</b></dt> 
<dd>treat lines as names even if they would parse as an offset</dd> 
<dt><b>-c</b>, <b>--chip</b> &lt;chip&gt;</dt> 
<dd>restrict scope to a particular chip</dd>
</dl>
<p><b>-C</b>, <b>--consumer</b> &lt;name&gt; consumer name applied to requested lines (default is 'gpioget')</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-l</b>, <b>--active-low</b></dt> 
<dd>treat the line as active low</dd> 
<dt><b>-p</b>, <b>--hold-period</b> &lt;period&gt;</dt> 
<dd>wait between requesting the lines and reading the values</dd> 
<dt><b>--numeric</b></dt> 
<dd>display line values as '0' (inactive) or '1' (active)</dd> 
<dt><b>-s</b>, <b>--strict</b></dt> 
<dd>abort if requested line names are not unique</dd> 
<dt><b>--unquoted</b></dt> 
<dd>don't quote line names</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Chips:</h3>
<dl> 
 
<dd>A GPIO chip may be identified by number, name, or path. e.g. '0', 'gpiochip0', and '/dev/gpiochip0' all refer to the same chip.</dd>
</dl> <h3>Periods:</h3>
<dl> 
 
<dd>Periods are taken as milliseconds unless units are specified. e.g. 10us. Supported units are 'm', 's', 'ms', and 'us' for minutes, seconds, milliseconds and microseconds respectively.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bartosz Golaszewski &lt;brgl@bgdev.pl&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: <br/> Bartosz Golaszewski &lt;brgl@bgdev.pl&gt; <br/> linux-gpio &lt;linux-gpio@vger.kernel.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017-2023 Bartosz Golaszewski License: GPL-2.0-or-later <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
