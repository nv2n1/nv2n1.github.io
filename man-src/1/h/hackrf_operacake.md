---
title: "hackrf_operacake(1)"
name: "hackrf_operacake"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_operacake/"
description: "hackrf_operacake – control of operacake board via hackrf"
---

<p>hackrf_operacake – control of operacake board via hackrf</p>
<dl> 
<dt>Specify either list, mode, or GPIO test option.</dt> 

</dl> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<p><b>-h</b>, <b>--help</b>: this help</p>
<p><b>-d</b>, <b>--device</b> &lt;n&gt;: specify a particular device by serial number</p>
<p><b>-o</b>, <b>--address</b> &lt;n&gt;: specify a particular operacake by address [default: 0x00]</p>
<p><b>-m</b>, <b>--mode</b> &lt;mode&gt;: specify switching mode [options: manual, frequency, time]</p>
<p><b>-a</b> &lt;port&gt;: set port connected to port A0</p>
<p><b>-b</b> &lt;port&gt;: set port connected to port B0</p>
<p><b>-f</b> &lt;min:max:port&gt;: automatically assign &lt;port&gt; for range &lt;min:max&gt; in MHz This argument can be repeated to specify a list of ports.</p>
<p><b>-t</b> &lt;port:dwell&gt;: in time mode, dwell on &lt;port&gt; for &lt;dwell&gt; samples. Specify only &lt;port&gt; to use the default dwell time (with -w). This argument can be repeated to specify a list of ports.</p>
<p><b>-w</b> &lt;n&gt;: set default dwell time in samples for time mode</p>
<p><b>-l</b>, <b>--list</b>: list available Opera Cake boards</p>
<p><b>-g</b>, <b>--gpio_test</b>: test GPIO functionality of an Opera Cake</p> <h2>SEE ALSO</h2>
<p>The primary source of documentation is the wiki on github:</p>
<p>https://github.com/mossmann/hackrf/wiki</p>
