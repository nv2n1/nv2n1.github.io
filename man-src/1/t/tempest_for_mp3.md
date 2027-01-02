---
title: "tempest_for_mp3(1)"
name: "tempest_for_mp3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tempest_for_mp3/"
description: "tempest_for_eliza – play your music with your computer monitor and AM radio"
---

<p>tempest_for_eliza – play your music with your computer monitor and AM radio</p> <h2>SYNOPSIS</h2>
<pre><code>tempest_for_eliza pixelclock x 1000000 HDisplay VDisplay HTotal VTotal * radio frequency play mode amplification filename</code></pre><h2>DESCRIPTION</h2>
<p>This program displays patterns on a computer monitor that can produce musical tones on AM radios tuned to the proper frequency.</p> <h2>OPTIONS</h2>
<p><i>pixelclock x 1000000</i>, <i>HDisplay</i>, <i>VDisplay</i>, <i>HTotal</i>, and <i>VTotal</i> all should be the same each time for your monitor. Use the <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1) application to determine these values.</p>
<p>As the name suggests, for the pixelclock parameter multiply the result given by <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1) by 1000000.</p>
<p>A usual sensible value for <i>radio frequency</i> is 10000000, or 10Mhz.</p> <h2>USAGE</h2>
<p>In order to play custom music, it needs to be converted. For this, see /usr/share/doc/tempest-for-eliza/mksong.sh.</p> <h2>AUTHORS</h2>
<p>The original idea for <i>tempest_for_eliza</i> was taken from Pekka Riikonen, who wrote the original tempest-AM-0.9 application. <i>tempest_for_eliza</i> was written by Erik Thiele.</p>
<p>This manual page was written by Luke Faraone lfaraone@debian.org for the <b>Debian GNU/Linux</b> system, but its use elsewhere is encouraged.</p> <h2>SEE ALSO</h2>
<p>tempest_for_eliza(1), <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1),</p>
<p>Additional documentation may be found at <a href="http://www.erikyyy.de/tempest/">http://www.erikyyy.de/tempest/</a>.</p>
