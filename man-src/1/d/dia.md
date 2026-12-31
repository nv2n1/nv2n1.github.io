---

title: "dia(1)"
name: "dia"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dia/"
description: "dia – a diagram drawing program"
---

<p>dia – a diagram drawing program</p> <h2>SYNOPSIS</h2>
<pre><code>dia [-c] [--credits] [-e OUTPUT] [--export=OUTPUT] [-L LAYER,LAYER,...] [--show-layers=LAYER,LAYER,...] [-h] [--help] [-n] [--nosplash] [-s WxH] [--size=WxH] [-t FORMAT] [--filter=TYPE] [-v] [--version] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Dia</b> is used to create diagrams. Dia has a number of basic tools, like lines and boxes but can also dynamically load <i>sheets</i>. A sheet is a collection of tools that are used in a certain type of diagram.</p>
<p>Most diagram objects in <b>Dia</b> have <i>connection points</i>. Lines can be connected to these connection points and this way graph structures can be formed. When objects are moved or resized the connections will follow the objects.</p>
<p>Diagrams drawn in <b>Dia</b> can be exported to various formats.</p> <h2>OPTIONS</h2>
<p><b>Dia</b> accepts the following options:</p>
<p><b>-c</b> <b>--credits</b></p>
<p>Display credits list and exit.</p>
<p><b>-e </b><b></b><i>OUTPUT</i> <b>--export=</b><b></b><i>OUTPUT</i></p>
<p>Export loaded file to OUTPUT and exit.</p>
<p><b>-h</b> <b>--help</b></p>
<p>Display a list of all commandline options.</p>
<p><b>-n</b> <b>--nosplash</b></p>
<p>Do not show the splash screen.</p>
<p><b>-s </b><b></b><i>WxH</i> <b>--size=</b><b></b><i>WxH</i></p>
<p>Export loaded file in decimal given width and/or height. It is allowed to only select width or height. E.g. <b>--size=</b><b></b><i>520x</i> exports an image that is 520 pixels wide, while <b>--size=</b><b></b><i>x900</i> exports an image of 900 pixels height.</p>
<p><br/>
<b>Note</b>
<br/>
This option is currently only implemented for the PNG export filter.</p> <p><b>-L </b><b></b><i>LAYER,LAYER,...</i> <b>--show-layers=</b><b></b><i>LAYER,LAYER,...</i></p>
<p>Only include specified layers when exporting. Layers can be specified either as a layer name, the layer number or a numeric range X-Y of layers. --show-layers=background,2-5 shows the layer named background and layers 2-5, --show-layers=2- shows layers 2 and up.</p>
<p><b>-t </b><b></b><i>TYPE</i> <b>--filter=</b><b></b><i>TYPE</i></p>
<p>Export loaded file with TYPE and exit. Formats and variants are described below.</p>
<p><b>--list-filters</b></p>
<p>List export filters/formats and exit.</p>
<p><b>-v</b> <b>--version</b></p>
<p>Display <b>dia</b> version and exit.</p> <h2>EXPORT FORMATS</h2>
<p>The following export formats are supported by <b>dia</b>. Most formats are implemented by plug-ins so their availability depends on compile- and runtime-configuration.</p>

<p>•cgm (Computer Graphics Metafile, ISO 8632)</p>

<p>•dia (Native dia diagram)</p>

<p>•dxf (Drawing Interchange File)</p>

<p>•eps or eps-builtin or eps-pango (Encapsulated PostScript)</p><p>The format specifications eps and eps-pango both use the font renderer of the Pango library, while eps-builtin uses a dia specific font renderer. If you have problems with Pango rendering, e.g. Unicode, try eps-builtin instead.</p> 
<p>•fig (XFig format)</p>

<p>•mp (TeX MetaPost macros)</p>

<p>•pdf (Portable Document Format)</p>

<p>•plt or hpgl (HP Graphics Language)</p>

<p>•png (Portable Network Graphics)</p>

<p>•shape (Dia Shape File)</p>

<p>•svg (Scalable Vector Graphics)</p><p>There are three different SVG exporters with Dia having different specializations. cairo-svg is turning text to shapes to become independent of font availability on the target system. dia-svg is based on Dia core code only. It's translating all Dia's rendering capabilities as closely as possible to SVG. svg-py - as SVG renderer implemented in Python - is producing plain SVG. It is the most hackable version to allow some user adaptions</p> 
<p>•pstricks-tex (TeX PSTricks macros)</p>

<p>•pgf-tex (TeX PGF/tikz macros)</p>

<p>•vdx (Visio Diagram XML)</p>

<p>•wpg (WordPerfect Graphics)</p>

<p>•wmf (Windows MetaFile)</p> <h2>FILES</h2>
<p><b>dia</b> creates a directory .dia in the user's home, which contains different files to store user preferences. To reset <b>dia</b> to it's default behaviour, just remove the respective file:</p>

<p>•defaults.dia: contains default values for elements (XML format).</p>

<p>•diarc: keeps <b>dia</b> preferences (ASCII).</p>

<p>•history: keeps the list of last edited diagrams (ASCII).</p>

<p>•menurc: contains an automated accelerator map dump (Lisp).</p>

<p>•persistence: contains GUI information, e.g. open windows (XML).</p>

<p>•pluginrc: the list of loaded plugins (XML).</p> <h2>SEE ALSO</h2>
<p><b>Pango</b>[1]</p>
<p>X (1)</p>
<p>xfig (1)</p>
<p>inkscape (1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999 Alexander Larsson.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHORS</h2>
<p>Alexander Larsson</p>
<p>This manual was written by Fredrik Hallenberg.</p> <h2>AUTHORS</h2>
<p><b>Fredrik Hallenberg</b> &lt;hallon@lysator.liu.se&gt;</p>
<p>Author.</p>
<p><b>W. Borgert</b> &lt;debacle@debian.org&gt;</p>
<p>Author.</p>
<p><b>Alan Horkan</b> &lt;horkana@tcd.ie&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999, 2004 Fredrik Hallenberg, W. Borgert, Alan Horkan</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Pango</dd>
</dl>
<p>http://www.pango.org/</p>
