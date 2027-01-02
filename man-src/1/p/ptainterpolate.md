---
title: "PTAInterpolate(1)"
name: "ptainterpolate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptainterpolate/"
description: "PTAInterpolate – Interpolate intermediate images between stereo photos."
---

<p>PTAInterpolate – Interpolate intermediate images between stereo photos.</p> <h2>SYNOPSIS</h2>
<pre><code>PTAInterpolate script_file [param2]</code></pre><h2>DESCRIPTION</h2>
<p><b>PTAInterpolate</b> Interpolate intermediate images between stereo photos.</p>
<p>Description: This program is an enhanced version of Helmut Dersch's original PTInterpolate program. PTInterpolate's source code was never released, so this program was written from scratch. It is believed that this program should function as a substitute for the original PTInterpolate program in most circumstances. Enhancements to the original PTInterpolate program include:</p>
<p>1. When used with the accompanying source code in the original distribution, the output is in TIFF format, not PSD (with an incorrect extension)</p>
<p>2. The output files produced by this program include a numeric value indicating the amount of the interplation position between left and right images</p>
<p>3. If no valid &quot;i&quot; lines are included in script, then this program triangulates the c lines, and ovrewrites the script file</p>
<p>Usage:</p>

<pre>  PTAInterpolate script.txt [param2]
</pre>
<p>Where &quot;param2&quot; is either an image index (0=left, 1=right) to be used when triangulating, or a filename prefix to be used when interpolating.</p> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.panotools.org/&gt;</p> <h2>AUTHORS</h2>
<p>Max Lyons, January 2007. Panorama Tools was originally created by Professor Helmut Dersch.</p>
