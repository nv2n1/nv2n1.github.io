---
title: "hackrf_biast(1)"
name: "hackrf_biast"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_biast/"
description: "hackrf_biast – antenna power utility"
---

<p>hackrf_biast – antenna power utility</p> <h2>DESCRIPTION</h2>
<p>hackrf_biast - HackRF antenna power bias-T configuration utility</p>
<p>enable/disable antenna power on the HackRF for compatibility with software that does not support this function Usage:</p>
<p><b>-h</b>, <b>--help</b>: this help</p>
<p><b>-R</b>: Reset all bias tee settings to device default. When combined with -r/-t/-o, those settings will take precedence.</p>
<p><b>-b</b>: &lt;mode&gt; : 1=Enable bias tee immediately, 0=disable immediately</p>
<p><b>-r</b>: &lt;mode&gt; : Set default bias tee power when device enters RX mode</p>
<p><b>-t</b>: &lt;mode&gt; : Set default bias tee power when device enters TX mode</p>
<p><b>-o</b>: &lt;mode&gt; : Set default bias tee power when device enters OFF mode</p>
<p><b>-d</b>: &lt;serial_number&gt;: Specify serial number of HackRF device to configure.</p> <h2>EXAMPLES</h2>
<p>hackrf_biast -R : Resets biast setting to default.</p>
<p>The -r/-t/-o options support the following mode settings:</p>
<dl> 
 
<dd>leave		do nothing when entering mode</dd> 
 
<dd>on		enable bias tee when entering mode</dd> 
 
<dd>off		disable bias tee when entering mode</dd>
</dl> <h2>SEE ALSO</h2>
<p>The primary source of documentation is the wiki on github:</p>
<p>https://github.com/mossmann/hackrf/wiki</p>
