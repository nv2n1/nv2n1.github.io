---
title: "easy_eliza(1)"
name: "easy_eliza"
section: "1"
letter: "e"
url: "/docs/linux/man/1-easy_eliza/"
description: "easy_eliza – wrapper around tempest_for_eliza"
---

<p>easy_eliza – wrapper around tempest_for_eliza</p> <h2>SYNOPSIS</h2>
<pre><code>easy_eliza music file</code></pre><h2>DESCRIPTION</h2>
<p>This program wraps tempest_for_eliza, which displays patterns on a computer monitor that can produce musical tones on AM radios tuned to the proper frequency.</p>
<p>Rather than requiring you to manually getting the parameters of your monitor, <i>easy_eliza</i> detects them at runtime.</p> <h2>OPTIONS</h2>
<p>The program accepts no additional options.</p> <h2>EXAMPLES</h2>
<p><b>$</b> easy_eliza /usr/share/doc/tempest-for-eliza/songs/forelise</p>
<p>Start TFE with the forelise song.</p> <h2>AUTHORS</h2>
<p>The original idea for <i>tempest_for_eliza</i> was taken from Pekka Riikonen, who wrote the original tempest-AM-0.9 application. <i>tempest_for_eliza</i> was written by Erik Thiele.</p>
<p><i>easy_eliza</i> was written by Luke Faraone lfaraone@debian.org to make <i>tempest_for_eliza</i> “dead-simple” to use.</p>
<p>This manual page was written by Luke Faraone lfaraone@debian.org for the <b>Debian GNU/Linux</b> system, but its use elsewhere is encouraged.</p> <h2>SEE ALSO</h2>
<p>tempest_for_eliza(1), tempest_for_mp3(1), <a href="/docs/linux/man/1-xvidtune/">xvidtune</a>(1),</p>
