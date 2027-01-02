---
title: "PTmender(1)"
name: "ptmender"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptmender/"
description: "PTmender – Replacement for PTStitcher"
---

<p>PTmender – Replacement for PTStitcher</p> <h2>SYNOPSIS</h2>
<pre><code>PTmender [options] script_filename images</code></pre><h2>DESCRIPTION</h2>
<p><b>PTmender</b> is a replacement for Professor Helmut Dersch's PTStitcher. Most useful features of PTStitcher have already been implemented, particularly:</p>
<ul> <li>Compatibility with existing command line and script usage</li> <li>Colour and brightness correction</li> <li>Multiple TIFF output</li> <li>PSD output with layer masks</li> <li>Flattened TIFF, JPEG and PNG output</li>
</ul>
<p>There is also new useful features not available in PTStitcher:</p>
<ul> <li>Cropped TIFF output</li> <li>LZW compression of TIFF output</li>
</ul>
<p>Features that haven't been implemented:</p>
<ul> <li>Support for VRML, PICT, QTVR, IVR</li> <li>Support for other-than-rectilinear lenses such as fisheyes</li> <li>Probably lots of other stuff</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>prefix</i></dt> 
<dd>Prefix for output filename, defaults to <i>pano</i>.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet run</dd> 
<dt><b>-h</b></dt> 
<dd>Output help summary.</dd> 
<dt><b>-s</b></dt> 
<dd>Sort the filenames provided on the command line in lexicographical order (and only on the command line)</dd>
</dl>
<p>If no images are specified on the command line, then the &quot;i&quot; lines are used. If &quot;i&quot; lines do not contain a valid filename then the &quot;o&quot; lines are used.</p> <h2>AUTHORS</h2>
<p>Panorama Tools was originally created by Professor Helmut Dersch, it's now maintained by Bruno Postle &lt;bruno@postle.net&gt;.</p>
<p>PTmender was written by Daniel M German &lt;dmgerman@uvic.ca&gt;.</p>
<p>This manpage was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the libpano13 package itself.</p>
