---
title: "vfb3ufo(1)"
name: "vfb3ufo"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfb3ufo/"
description: "vfb3ufo – convert a FontLab Studio 5 VFB file to UFO"
---

<p>vfb3ufo – convert a FontLab Studio 5 VFB file to UFO</p> <h2>SYNOPSIS</h2>
<pre><code>vfb3ufo [options] inputpath [outputpath]</code></pre><h2>DESCRIPTION</h2>
<p><b>vfb3ufo</b> converts a FontLab Studio 5 VFB file to one UFO per master, in contrast to FontLab's own <b>vfb2ufo</b> converter, which only outputs UFO v2 and contains serious bugs. The command line options are compatible to FontLab's <b>vfb2ufo</b>.</p>
<p>The output is a normalized UFO v3, written to <i>inputpath</i>.ufo (compressed to <i>inputpath</i>.ufoz with <b>-z</b> ) in the same directory as the input file, unless a <i>outputpath</i> or the <b>-p</b> option is given. Existing files will not be overwritten unless <b>-fo</b> is specified.</p>
<p>Features of the conversion include the output of FontLab user data (font and glyph level), mark colors written to the official UFO v3 lib key, guideline data written to the official UFO v3 elements, anchors preserved in composite glyphs, PostScript hinting written to the Adobe lib key, TrueType hinting supported in composite glyphs, and support for more UFO font info attributes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>-p</b>, <b>--path</b> <b><i>PATH</i></b></dt> 
<dd>Output folder for the resulting UFO.</dd> 
<dt><b>-fo</b>, <b>--force-overwrite</b></dt> 
<dd>Force overwrite of existing output files.</dd> 
<dt><b>-g</b>, <b>--keep-groups</b></dt> 
<dd>Don't move non-kerning groups from groups.plist to feature code.</dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Serialize UFO as JSON; combine with <b>-z</b> to write JSON without line breaks/indentation.</dd> 
<dt><b>-k</b>, <b>--add-kerning-groups</b></dt> 
<dd>Add kerning groups to feature code.</dd> 
<dt><b>-ttx</b>, <b>--ttx</b></dt> 
<dd>Convert binary OpenType Layout data using TTX-like format.</dd> 
<dt><b>-64</b>, <b>--base64</b></dt> 
<dd>Write GLIF lib 'data' section using base64.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>No display (silent mode).</dd> 
<dt><b>-n</b>, <b>--no-normalize</b></dt> 
<dd>Don't normalize the UFOs (faster).</dd> 
<dt><b>-nops</b>, <b>--no-postscript-hints</b></dt> 
<dd>Don't output PostScript hinting.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print debugging output.</dd> 
<dt><b>-z</b>, <b>--zip</b></dt> 
<dd>Write UFOZ (compressed UFO).</dd> 
<dt><b>-m</b>, <b>--minimal</b></dt> 
<dd>Parse only a minimal amount of data, drop missing glyphs from groups, etc.</dd> 
<dt><b>-u</b>, <b>--unicode-strings</b></dt> 
<dd>Force strings to be interpreted as Unicode instead of Windows-1252.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>inputpath</i></dt> 
<dd>Input file path (.vfb).</dd> 
<dt><i>outputpath</i></dt> 
<dd>Optional output file path (.ufo[z]).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vfb2json</b>(1), <b>vfb2tth</b>(1), <b>vfbcu2qu</b>(1), <b>vfbdiff</b>(1)</p>
