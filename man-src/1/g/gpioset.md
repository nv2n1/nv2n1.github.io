---
title: "gpioset(1)"
name: "gpioset"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpioset/"
description: "gpioset – libgpiod command-line utility"
---

<p>gpioset – libgpiod command-line utility</p> <h2>SYNOPSIS</h2>
<pre><code>gpioset [OPTIONS] &lt;line=value&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Set values of GPIO lines.</p>
<p>Lines are specified by name, or optionally by offset if the chip option is provided. Values may be '1' or '0', or equivalently 'active'/'inactive' or 'on'/'off'.</p>
<p>The line output state is maintained until the process exits, but after that is not guaranteed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--banner</b></dt> 
<dd>display a banner on successful startup</dd> 
<dt><b>-b</b>, <b>--bias</b> &lt;bias&gt;</dt> 
<dd>specify the line bias Possible values: 'pull-down', 'pull-up', 'disabled'. (default is to leave bias unchanged)</dd> 
<dt><b>--by-name</b></dt> 
<dd>treat lines as names even if they would parse as an offset</dd> 
<dt><b>-c</b>, <b>--chip</b> &lt;chip&gt;</dt> 
<dd>restrict scope to a particular chip</dd>
</dl>
<p><b>-C</b>, <b>--consumer</b> &lt;name&gt; consumer name applied to requested lines (default is 'gpioset')</p>
<dl> 
<dt><b>-d</b>, <b>--drive</b> &lt;drive&gt;</dt> 
<dd>specify the line drive mode Possible values: 'push-pull', 'open-drain', 'open-source'. (default is 'push-pull')</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-l</b>, <b>--active-low</b></dt> 
<dd>treat the line as active low</dd> 
<dt><b>-p</b>, <b>--hold-period</b> &lt;period&gt;</dt> 
<dd>the minimum time period to hold lines at the requested values</dd> 
<dt><b>-s</b>, <b>--strict</b></dt> 
<dd>abort if requested line names are not unique</dd> 
<dt><b>-t</b>, <b>--toggle</b> &lt;period&gt;[,period]...</dt> 
<dd>toggle the line(s) after the specified period(s) If the last period is 0 then gpioset exits else the sequence repeats.</dd> 
<dt><b>--unquoted</b></dt> 
<dd>don't quote line names</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-z</b>, <b>--daemonize</b></dt> 
<dd>set values then detach from the controlling terminal</dd>
</dl> <h3>Chips:</h3>
<dl> 
 
<dd>A GPIO chip may be identified by number, name, or path. e.g. '0', 'gpiochip0', and '/dev/gpiochip0' all refer to the same chip.</dd>
</dl> <h3>Periods:</h3>
<dl> 
 
<dd>Periods are taken as milliseconds unless units are specified. e.g. 10us. Supported units are 'm', 's', 'ms', and 'us' for minutes, seconds, milliseconds and microseconds respectively.</dd>
</dl> <h2>NOTE</h2>
<dl> 
 
<dd>It should not be assumed that a line will retain its state after gpioset exits. When a process exits, any GPIO lines it has requested are automatically released. Once released, the state of a line may be modified by the kernel or another process. To guarantee the requested value, by default gpioset does not exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bartosz Golaszewski &lt;brgl@bgdev.pl&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: <br/> Bartosz Golaszewski &lt;brgl@bgdev.pl&gt; <br/> linux-gpio &lt;linux-gpio@vger.kernel.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017-2023 Bartosz Golaszewski License: GPL-2.0-or-later <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
