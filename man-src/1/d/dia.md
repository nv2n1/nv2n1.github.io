---

title: "dia(1)"
name: "dia"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dia/"
description: "dia – a diagram drawing program"
---

<p> dia &#8211; a diagram drawing program </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>dia</code> [<code>-c</code>] [<code>--credits</code>] [<code>-e&nbsp;</code><i>OUTPUT</i>] [<code>--export=</code><i>OUTPUT</i>] [<code>-L&nbsp;</code><i>LAYER,LAYER,&#8230;</i>] [<code>--show-layers=</code><i>LAYER,LAYER,&#8230;</i>] [<code>-h</code>] [<code>--help</code>] [<code>-n</code>] [<code>--nosplash</code>] [<code>-s&nbsp;</code><i>WxH</i>] [<code>--size=</code><i>WxH</i>] [<code>-t&nbsp;</code><i>FORMAT</i>] [<code>--filter=</code><i>FORMAT</i>] [<code>-v</code>] [<code>--version</code>] [file &#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>Dia</code></p>
<dd>is used to create diagrams. Dia has a number of basic tools, like lines and boxes but can also dynamically load <i>sheets</i>. A sheet is a collection of tools that are used in a certain type of diagram. </dd>
<p> Most diagram objects in <code>Dia</code> have <i>connection points</i>. Lines can be connected to these connection points and this way graph structures can be formed. When objects are moved or resized the connections will follow the objects. </p>
<p> Diagrams drawn in <code>Dia</code> can be exported as PostScript.</p>
<h2>OPTIONS</h2>
<p> <code>Dia</code> accepts the following options: </p>
<p> <code>-c</code> <code>--credits</code></p>
<dl>
<dd> Display credits list and exit.</dd></dl>
<p> <code>-e </code><i>OUTPUT</i> <code>--export=</code><i>OUTPUT</i></p>
<dl>
<dd> Export loaded file to OUTPUT and exit.</dd></dl>
<p> <code>-h</code> <code>--help</code></p>
<dl>
<dd> Display a list of all commandline options.</dd></dl>
<p> <code>-n</code> <code>--nosplash</code></p>
<dl>
<dd> Do not show the splash screen.</dd></dl>
<p> <code>-s </code><i>WxH</i> <code>--size=</code><i>WxH</i></p>
<dl>
<dd> Export loaded file in decimal given width and/or height. It is allowed to only select width or height. E.g. <code>--size=</code><i>520x</i> exports an image that is 520 pixels wide, while <code>--size=</code><i>x900</i> exports an image of 900 pixels height. </dd>
<dl>
<dd>
  <code>Note</code> <br/>
 This option is currently only implemented for the PNG export filter. </dd>
</dl>
</dl>
<p> <code>-L </code><i>LAYER,LAYER,&#8230;</i> <code>--show-layers=</code><i>LAYER,LAYER,&#8230;</i></p>
<dl>
<dd> Only include specified layers when exporting. Layers can be specified either as a layer name, the layer number or a numeric range X-Y of layers. &#8211;show-layers=background,2-5 shows the layer named background and layers 2-5, &#8211;show-layers=2- shows layers 2 and up.</dd></dl>
<p> <code>-t </code><i>FORMAT</i> <code>--export-to-format=</code><i>FORMAT</i></p>
<dl>
<dd> Export loaded file in FORMAT and exit. Format are described below.</dd></dl>
<p> <code>-v</code> <code>--version</code></p>
<dl>
<dd> Display <code>dia</code> version and exit.</dd></dl>
<h2>EXPORT FORMATS</h2>
<p> The following export formats are supported by <code>dia</code>. </p>
<dl>
<dd> &bull; cgm (Computer Graphics Metafile, ISO 8632)</dd></dl>
<dl>
<dd> &bull; dia (Native dia diagram)</dd></dl>
<dl>
<dd> &bull; dxf (Drawing Interchange File)</dd></dl>
<dl>
<dd> &bull; eps or eps-builtin or eps-pango (Encapsulated PostScript) </dd>
<p> The format specifications eps and eps-pango both use the font renderer of the Pango library, while eps-builtin uses a dia specific font renderer. If you have problems with Pango rendering, e.g. Unicode, try eps-builtin instead.</dl>
<dl>
<dd> &bull; fig (XFig format)</dd></dl>
<dl>
<dd> &bull; mp (TeX MetaPost macros)</dd></dl>
<dl>
<dd> &bull; plt or hpgl (HP Graphics Language)</dd></dl>
<dl>
<dd> &bull; png (Portable Network Graphics)</dd></dl>
<dl>
<dd> &bull; shape (Dia Shape File)</dd></dl>
<dl>
<dd> &bull; svg (Scalable Vector Graphics)</dd></dl>
<dl>
<dd> &bull; tex (TeX PSTricks macros)</dd></dl>
<dl>
<dd> &bull; wpg (WordPerfect Graphics)</dd></dl>
<dl>
<dd> &bull; wmf (Windows MetaFile)</dd></dl>
<h2>FILES</h2>
<p> <code>dia</code> creates a directory .dia in the user&#8217;s home, which contains different files to store user preferences. To reset <code>dia</code> to it&#8217;s default behaviour, just remove the respective file: </p>
<dl>
<dd> &bull; defaults.dia: contains default values for elements (XML format).</dd></dl>
<dl>
<dd> &bull; diarc: keeps <code>dia</code> preferences (ASCII).</dd></dl>
<dl>
<dd> &bull; history: keeps the list of last edited diagrams (ASCII).</dd></dl>
<dl>
<dd> &bull; menurc: contains an automated accelerator map dump (Lisp).</dd></dl>
<dl>
<dd> &bull; persistence: contains GUI information, e.g. open windows (XML).</dd></dl>
<dl>
<dd> &bull; pluginrc: the list of loaded plugins (XML).</dd></dl>
<h2>SEE ALSO</h2>
<p> m[blue]<code>Pango</code>m[][1] </p>
<p> X (1) </p>
<p> xfig (1) </p>
<p> inkscape (1)</p>
<h2>COPYRIGHT</h2>
<p> Copyright 1999 Alexander Larsson. </p>
<p> Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>
<h2>AUTHORS</h2>
<p> Alexander Larsson </p>
<p> This manual was written by Fredrik Hallenberg.</p>
<h2>AUTHORS</h2>
<p> <code>Fredrik Hallenberg</code> &lt;hallon [at] lysator.liu.se&gt;</p>
<dl>
<dd> Author.</dd></dl>
<p> <code>W. Borgert</code> &lt;debacle [at] debian.org&gt;</p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Alan Horkan</code> &lt;horkana [at] tcd.ie&gt;</p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 1999, 2004 Fredrik Hallenberg, W. Borgert, Alan Horkan </p>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> Pango</dd>
<dl>
<dd> <a rel="nofollow" href="http://www.pango.org/">http://www.pango.org/</a></dd></dl>
</dl>
