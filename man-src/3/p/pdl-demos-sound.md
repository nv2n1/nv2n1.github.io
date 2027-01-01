---
title: "PDL::Demos::Sound(3)"
name: "pdl-demos-sound"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-demos-sound/"
description: "PDL::Demos::Sound – play PDL-generated sounds"
---

<p>PDL::Demos::Sound – play PDL-generated sounds</p> <h2>DESCRIPTION</h2>
<p>This module is intended to be auto-discovered by the mechanisms of PDL::Demos. That module also defines our interface.</p>
<p>The demo creates some simple sound waves (a scale and a chord) and pipes them to an external sound player program. It knows how to invoke &quot;aplay&quot; (from alsa-utils), &quot;play&quot; and &quot;sox&quot; (the latter two from SoX - Sound eXchange). All of these are available as packages in Linux distributions, SoX is also available from &lt;https://sourceforge.net/projects/sox/&gt; for Microsoft Windows and MacOS.</p>
<p>If no suitable player is discovered, the demo does not die but shows an explanation where to obtain them.</p>
