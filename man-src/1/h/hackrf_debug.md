---
title: "hackrf_debug(1)"
name: "hackrf_debug"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_debug/"
description: "hackrf_debug – register manipultion tool"
---

<p>hackrf_debug – register manipultion tool</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<p><b>-h</b>, <b>--help</b>: this help</p>
<p><b>-n</b>, <b>--register</b> &lt;n&gt;: set register number for read/write operations</p>
<p><b>-r</b>, <b>--read</b>: read register specified by last <b>-n</b> argument, or all registers</p>
<p><b>-w</b>, <b>--write</b> &lt;v&gt;: write register specified by last <b>-n</b> argument with value &lt;v&gt;</p>
<p><b>-c</b>, <b>--config</b>: print SI5351C multisynth configuration information</p>
<p><b>-d</b>, <b>--device</b> &lt;s&gt;: specify a particular device by serial number</p>
<p><b>-m</b>, <b>--max2837</b>: target MAX2837</p>
<p><b>-s</b>, <b>--si5351c</b>: target SI5351C</p>
<p><b>-f</b>, <b>--rffc5072</b>: target RFFC5072</p>
<p><b>-g</b>, <b>--gateware</b>: target gateware registers</p>
<p><b>-P</b>, <b>--fpga</b> &lt;n&gt;: load the n-th bitstream to the FPGA</p>
<p><b>-1</b>, <b>--p1</b> &lt;n&gt;: P1 control</p>
<p><b>-2</b>, <b>--p2</b> &lt;n&gt;: P2 control</p>
<p><b>-C</b>, <b>--clkin</b> &lt;0/1&gt;: CLKIN control (0 for P1_CLKIN, 1 for P22_CLKIN)</p>
<p><b>-N</b>, <b>--narrowband</b> &lt;0/1&gt;: narrowband filter disable/enable</p>
<p><b>-S</b>, <b>--state</b>: display M0 state</p>
<p><b>-T</b>, <b>--tx-underrun-limit</b> &lt;n&gt;: set TX underrun limit in bytes (0 for no limit)</p>
<p><b>-R</b>, <b>--rx-overrun-limit</b> &lt;n&gt;: set RX overrun limit in bytes (0 for no limit)</p>
<p><b>-u</b>, <b>--ui</b> &lt;1/0&gt;: enable/disable UI</p>
<p><b>-l</b>, <b>--leds</b> &lt;state&gt;: configure LED state (0 for all off, 1 for default)</p>
<p><b>-t</b>, <b>--selftest</b>: read self-test report</p>
<p><b>-o</b>, <b>--rtc-osc</b>: test 32.768kHz RTC oscillator</p>
<p><b>-a</b>, <b>--adc</b> &lt;channel&gt;: read value from an ADC channel. Add 0x80 for alternate pin</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hackrf_debug --si5351c -n 0 -r</dt> 
<dd># reads from si5351c register 0</dd> 
<dt>hackrf_debug --si5351c -c</dt> 
<dd># displays si5351c multisynth configuration</dd> 
<dt>hackrf_debug --rffc5072 -r</dt> 
<dd># reads all rffc5072 registers</dd> 
<dt>hackrf_debug --max2837 -n 10 -w 22 # writes max2837 register 10 with 22 decimal</dt> 
 
<dt>hackrf_debug --state # displays M0 state</dt> 

</dl> <h2>SEE ALSO</h2>
<p>The primary source of documentation is the wiki on github:</p>
<p>https://github.com/mossmann/hackrf/wiki</p>
