---
title: "g.pnmcomp(1)"
name: "g-pnmcomp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-pnmcomp/"
description: "g.pnmcomp – Overlays multiple PPM image files."
---

<p><i></i><b>g.pnmcomp</b> - Overlays multiple PPM image files.</p> <h2>KEYWORDS</h2>
<p>general, display</p> <h2>SYNOPSIS</h2>
<p>g.pnmcomp g.pnmcomp --help g.pnmcomp input=name[,name,...] [mask=name[,name,...]] [opacity=float[,float,...]] output=name [output_mask=name] width=integer height=integer [bgcolor=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input file(s)</dd> 
<dt><b>mask</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input mask file(s)</dd> 
<dt><b>opacity</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Layer opacities</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file</dd> 
<dt><b>output_mask</b>=<i>name</i></dt> 
<dd>Name for output mask file</dd> 
<dt><b>width</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Image width</dd> 
<dt><b>height</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Image height</dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name or R:G:B triplet</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.pnmcomp</i> isn’t meant for end users. It’s an internal tool for use by <i>wxGUI</i>.</p>
<p>In essence, <i>g.pnmcomp</i> generates a PPM image by overlaying a series of PPM/PGM pairs (PPM = RGB image, PGM = alpha channel).</p> <h2>NOTES</h2>
<p>The intention is that <i>d.*</i> modules will emit PPM/PGM pairs (by way of the PNG-driver code being integrated into Display Library). The GUI will manage a set of layers; each layer consists of the data necessary to generate a PPM/PGM pair. Whenever the layer &quot;stack&quot; changes (by adding, removing, hiding, showing or re-ordering layers), the GUI will render any layers for which it doesn’t already have the PPM/PGM pair, then re-run <i>g.pnmcomp</i> to generate the final image (just redoing the composition is a lot faster than redrawing everything).</p>
<p>A C/C++ GUI would either have <i>g.pnmcomp’s</i> functionality (image composition) built-in, or would use the system’s graphics API to perform composition (for translucent layers, you would need OpenGL or the Render extension, or something else which supports translucent rendering).</p>
<p>Tk doesn’t support transparent (masked) true-colour images (it does support transparent GIFs, but that’s limited to 256 colours), and an image composition routine in Tcl would be unacceptably slow, hence the existence of <i>g.pnmcomp</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.cairocomp</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: g.pnmcomp source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
