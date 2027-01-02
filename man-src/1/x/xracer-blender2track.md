---
title: "xracer-blender2track(1)"
name: "xracer-blender2track"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xracer-blender2track/"
description: "xracer-blender2track – generate a XRacer track from a Blender exported description file"
---

<p>xracer-blender2track – generate a XRacer track from a Blender exported description file</p> <h2>SYNOPSIS</h2>
<p>xracer-blender2track [ --verbose ] [ --silent ] [ --only-scenery ] [ --track-height=TRACK_HEIGHT ] [ --track-depth=TRACK_DEPTH] [ --track-expansion=FACTOR ] [ blender.export ] [ OBJ,TEXTURE,TEXSCALE,ROTATION [ ... ] ]</p><p>xracer-blender2track help | ?</p><h2>DESCRIPTION</h2>
<p><i>xracer-blender2track</i> is a perl script that takes a track description file exported from Blender with help of the xracer-blenderexport Python module. It generates a C source file that contains code suitable to be used as a track description in the game XRacer.</p> <h2>SEE ALSO</h2>
<p><b>xracer</b>(6), <b>xracer-mkcraft</b>(1p), <b>XRacer::BVRML</b>(3pm)</p> <h2>AUTHOR</h2>
<p>This documentation for <b>xracer-blender2track</b> was written by Filip Van Raemdonck (mechanix@digibel.org) for the Debian prepackaged version of XRacer. It is uncertain which of the persons listed in the AUTHORS file distributed with the XRacer sources has written the actual script.</p>
