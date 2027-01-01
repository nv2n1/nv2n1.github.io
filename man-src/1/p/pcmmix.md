---
title: "pcmmix(1)"
name: "pcmmix"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcmmix/"
description: "pcmmix – PCM mixer"
---

<p>pcmmix – PCM mixer</p> <h2>Syntax</h2>
<p><b>pcmmix</b> [<b>-ap</b>] [<b>-t</b> <i>p/q</i>] <i>file</i>...</p> <h2>Description</h2>
<p>pcmmix will mix two or more input streams (assumed to be LE16 PCM, and of the same number of channels). It can do so in either arpeggiated or polyphonic mode.</p> <h2>Options</h2>
<p><b>-a</b> Select arpeggio mode.</p>
<p><b>-p</b> Select polyphony mode.</p>
<p><b>-r</b> <i>rate</i> Input sample rate (default: 48000).</p>
<p><b>-t</b> <i>p/q</i> Defines the length of one arpeggio block in which data from all input sources will be round-robined within, as p/q seconds. (default: 80/1086)</p> <h2>Examples</h2>
<ul> <li>Entertainer from FOG: `pcmmix -t 160/1086 &lt;(bsvplay --pianoman entrtan1.mus) &lt;(bsvplay --pianoman entrtan2.mus) &lt;(bsvplay --pianoman entrtan3.mus) &lt;(bsvplay --pianoman entrtan4.mus) | aplay -fcd -r48000 -c1`</li> <li>IHOLD from FOG: `pcmmix -t 80/1086 &lt;(bsvplay --pianoman ihold1.mus) &lt;(bsvplay --pianoman ihold2.mus) &lt;(bsvplay --pianoman ihold3.mus) &lt;(bsvplay --pianoman ihold4.mus) | aplay -fcd -r48000 -c1`</li>
</ul> <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1), <b>bsvplay</b>(1), <b>hxtools</b>(7), <b>qplay</b>(1)</p>
