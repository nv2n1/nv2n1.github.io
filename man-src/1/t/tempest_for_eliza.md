---
title: "tempest_for_eliza(1)"
name: "tempest_for_eliza"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tempest_for_eliza/"
description: "tempest_for_eliza – play songs with your computer monitor and AM radio"
---

<p>tempest_for_eliza – play songs with your computer monitor and AM radio</p> <h2>SYNOPSIS</h2>
<pre><code>tempest_for_eliza pixelclock x 1000000 HDisplay VDisplay HTotal radio frequency music file</code></pre><h2>DESCRIPTION</h2>
<p>This program displays patterns on a computer monitor that can produce musical tones on AM radios tuned to the proper frequency.</p> <h2>OPTIONS</h2>
<p><i>pixelclock x 1000000</i>, <i>HDisplay</i>, <i>VDisplay</i>, and <i>HTotal</i> all should be the same each time for your monitor. Use the <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1) application to determine these values.</p>
<p>As the name suggests, for the pixelclock parameter multiply the result given by <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1) by 1000000.</p>
<p>A usual sensible value for <i>radio frequency</i> is 10000000, or 10Mhz.</p>
<p>To exit the application, click the window it produces.</p> <h2>EXAMPLES</h2>
<p><b>$</b> tempest_for_eliza 119000000 1680 1050 1840 10000000 /usr/share/doc/tempest-for-eliza/songs/forelise</p>
<p>Start TFE on a monitor with pixelclock 119, 1680x1050 resolution, and a VDisplay of 1840, to be accessed in the 10Mhz band.</p> <h2>AUTHORS</h2>
<p>The original idea for <i>tempest_for_eliza</i> was taken from Pekka Riikonen, who wrote the original tempest-AM-0.9 application. <i>tempest_for_eliza</i> was written by Erik Thiele.</p>
<p>This manual page was written by Luke Faraone lfaraone@debian.org for the <b>Debian GNU/Linux</b> system, but its use elsewhere is encouraged.</p> <h2>SEE ALSO</h2>
<p>tempest_for_mp3(1), <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1),</p>
<p>Additional documentation may be found at <a href="http://www.erikyyy.de/tempest/">http://www.erikyyy.de/tempest/</a>.</p>
