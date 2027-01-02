---
title: "pekwm_screenshot(1)"
name: "pekwm_screenshot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pekwm_screenshot/"
description: "pekwm_screenshot – a simple screenshot application"
---

<p>pekwm_screenshot – a simple screenshot application</p>

 <h2>SYNOPSIS</h2>
<pre><code>pekwm_screenshot [--display] [output.png]</code></pre><h2>DESCRIPTION</h2>
<p>pekwm_screenshot is a simple screenshot application bundled together with pekwm.</p>

<p>Run without any arguments pekwm_screenshot will output an image in the current directory named pekwm_screenshot-YYMMDDTHHMMSS-WIDTHxHEIGHT.png where WIDTH and HEIGHT correspond to the size of the display.</p>

<p>If a file name is given it will be used as is without any processing supported.</p>

 <h2>OPTIONS</h2>
<p><b>--help</b> Show help information.</p>

<p><b>--display</b> <i>DISPLAY</i> Connect to DISPLAY instead of DISPLAY set in environment.</p>

<p><b>--wait</b> <i>seconds</i> to wait before taking screenshot.</p>
