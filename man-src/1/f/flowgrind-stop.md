---
title: "flowgrind-stop(1)"
name: "flowgrind-stop"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flowgrind-stop/"
description: "flowgrind-stop – helper tool for the advanced TCP traffic generator flowgrind"
---

<p>flowgrind-stop – helper tool for the advanced TCP traffic generator flowgrind</p>
 <h2>SYNOPSIS</h2>
<pre><code>flowgrind-stop [OPTION]... [ADDRESS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>flowgrind-stop</b> is a helper tool for the advanced TCP traffic generator flowgrind(1). Using <b>flowgrind-stop</b> any <b>flowgrindd</b>(1) daemon can be instructed to terminate all active flows. This can be used to stop all tests in case the controller lost connection with the daemons.</p>
 <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version information and exit  </dd>
</dl> <h2>EXAMPLE</h2>
<p>flowgrind-stop localhost 127.2.3.4:5999 example.com</p>
 <h2>AUTHORS</h2>
<p>Flowgrind was original started by Daniel Schaffrath. The distributed measurement architecture and advanced traffic generation were later on added by Tim Kosse and Christian Samsel. Currently, flowgrind is developed and maintained Arnd Hannemann and Alexander Zimmermann.</p>
 <h2>BUGS</h2>
<p>The development and maintenance of flowgrind is primarily done via github &lt;<b>https://github.com/flowgrind/flowgrind</b>&gt;. Please report bugs via the issue webpage &lt;<b>https://github.com/flowgrind/flowgrind/issues</b>&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>flowgrind</b>(1), <b>flowgrindd</b>(1)</p>
