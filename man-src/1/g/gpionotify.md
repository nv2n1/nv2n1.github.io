---
title: "gpionotify(1)"
name: "gpionotify"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpionotify/"
description: "gpionotify – libgpiod command-line utility"
---

<p>gpionotify – libgpiod command-line utility</p> <h2>SYNOPSIS</h2>
<pre><code>gpionotify [OPTIONS] &lt;line&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Wait for changes to info on GPIO lines and print them to standard output.</p>
<p>Lines are specified by name, or optionally by offset if the chip option is provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--banner</b></dt> 
<dd>display a banner on successful startup</dd> 
<dt><b>--by-name</b></dt> 
<dd>treat lines as names even if they would parse as an offset</dd> 
<dt><b>-c</b>, <b>--chip</b> &lt;chip&gt;</dt> 
<dd>restrict scope to a particular chip</dd> 
<dt><b>-e</b>, <b>--event</b> &lt;event&gt;</dt> 
<dd>specify the events to monitor Possible values: 'requested', 'released', 'reconfigured'. (default is all events)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-F</b>, <b>--format</b> &lt;fmt&gt;</dt> 
<dd>specify a custom output format</dd> 
<dt><b>--idle-timeout</b> &lt;period&gt;</dt> 
<dd>exit gracefully if no events occur for the period specified</dd> 
<dt><b>--localtime</b></dt> 
<dd>convert event timestamps to local time</dd> 
<dt><b>-n</b>, <b>--num-events</b> &lt;num&gt;</dt> 
<dd>exit after processing num events</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't generate any output</dd> 
<dt><b>-s</b>, <b>--strict</b></dt> 
<dd>abort if requested line names are not unique</dd> 
<dt><b>--unquoted</b></dt> 
<dd>don't quote line or consumer names</dd> 
<dt><b>--utc</b></dt> 
<dd>convert event timestamps to UTC</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Chips:</h3>
<dl> 
 
<dd>A GPIO chip may be identified by number, name, or path. e.g. '0', 'gpiochip0', and '/dev/gpiochip0' all refer to the same chip.</dd>
</dl> <h3>Periods:</h3>
<dl> 
 
<dd>Periods are taken as milliseconds unless units are specified. e.g. 10us. Supported units are 'm', 's', 'ms', and 'us' for minutes, seconds, milliseconds and microseconds respectively.</dd>
</dl> <h3>Format specifiers:</h3>
<dl> 
<dt>%o</dt> 
<dd>GPIO line offset</dd> 
<dt>%l</dt> 
<dd>GPIO line name</dd> 
<dt>%c</dt> 
<dd>GPIO chip name</dd> 
<dt>%e</dt> 
<dd>numeric info event type ('1' - requested, '2' - released or '3' - reconfigured)</dd> 
<dt>%E</dt> 
<dd>info event type ('requested', 'released' or 'reconfigured')</dd> 
<dt>%a</dt> 
<dd>line attributes</dd> 
<dt>%C</dt> 
<dd>consumer</dd> 
<dt>%S</dt> 
<dd>event timestamp as seconds</dd> 
<dt>%U</dt> 
<dd>event timestamp as UTC</dd> 
<dt>%L</dt> 
<dd>event timestamp as local time</dd>
</dl> <h2>AUTHOR</h2>
<p>Bartosz Golaszewski &lt;brgl@bgdev.pl&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: <br/> Bartosz Golaszewski &lt;brgl@bgdev.pl&gt; <br/> linux-gpio &lt;linux-gpio@vger.kernel.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017-2023 Bartosz Golaszewski License: GPL-2.0-or-later <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
