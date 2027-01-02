---
title: "hackrf_clock(1)"
name: "hackrf_clock"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_clock/"
description: "hackrf_clock – clock configuration utility"
---

<p>hackrf_clock – clock configuration utility</p> <h2>DESCRIPTION</h2>
<p>hackrf_clock - HackRF clock configuration utility Usage:</p>
<p><b>-h</b>, <b>--help</b>: this help</p>
<p><b>-r</b>, <b>--read</b> &lt;clock_num&gt;: read settings for clock_num</p>
<p><b>-a</b>, <b>--all</b>: read settings for all clocks</p>
<p><b>-i</b>, <b>--clkin</b> get CLKIN status</p>
<p><b>-o</b>, <b>--clkout</b> &lt;clkout_enable&gt;: enable/disable CLKOUT</p>
<p><b>-1</b>, <b>--p1</b> &lt;signal&gt;: select the HackRF Pro P1 SMA connector signal (default: clkin) one of: clkin, trigger_in, trigger_out, p22_clkin, pps_out, aux_clk1, aux_clk2, off</p>
<p><b>-2</b>, <b>--p2</b> &lt;signal&gt;: select the signal for the HackRF Pro P2 SMA connector (default: clkout) one of: clkout, trigger_in, trigger_out</p>
<p><b>-d</b>, <b>--device</b> &lt;serial_number&gt;: Serial number of desired HackRF.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>hackrf_clock -r 3 : prints settings for CLKOUT</dd>
</dl> <h2>SEE ALSO</h2>
<p>The primary source of documentation is the wiki on github:</p>
<p>https://github.com/mossmann/hackrf/wiki</p>
