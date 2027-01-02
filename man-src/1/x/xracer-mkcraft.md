---
title: "xracer-mkcraft(1)"
name: "xracer-mkcraft"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xracer-mkcraft/"
description: "xracer-mkcraft – generate a XRacer vehicle from a Blender VRML file"
---

<p>xracer-mkcraft – generate a XRacer vehicle from a Blender VRML file</p> <h2>SYNOPSIS</h2>
<pre><code>xracer-mkcraft [ --output OUTPUTFILE ] [ --verbose ] [ INPUTFILE ]</code></pre><h2>DESCRIPTION</h2>
<p><i>xracer-mkcraft</i> is a perl script that takes a Blender VRML file (.wrl) INPUTFILE and optionally generates a C source file OUTPUTFILE that contains code suitable to be used as a vehicle description in the game XRacer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--output</b> <i>OUTPUTFILE</i></dt> 
<dd>Specifies the C source file to write the vehicle description to. If omitted, <b>xracer-mkcraft</b> just processes the INPUTFILE and checks for validity.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose in the processing of the .wrl INPUTFILE</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xracer</b>(6), <b>XRacer::BVRML</b>(3pm)</p> <h2>AUTHOR</h2>
<p>This documentation for <b>xracer-mkcraft</b> was written by Filip Van Raemdonck (mechanix@digibel.org) for the Debian prepackaged version of XRacer. It is uncertain which of the persons listed in the AUTHORS file distributed with the XRacer sources has written the actual script.</p>
