---
title: "d.font(1)"
name: "d-font"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-font/"
description: "d.font – Selects the font in which text will be displayed on the user’s graphics monitor."
---

<p><i></i><b>d.font</b> - Selects the font in which text will be displayed on the user’s graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, settings</p> <h2>SYNOPSIS</h2>
<p>d.font d.font --help d.font [-lv] [font=string] [path=name] [charset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>List fonts</dd> 
<dt><b>-v</b></dt> 
<dd>List fonts verbosely</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Choose new current font <br/> Default: <i>romans</i></dd> 
<dt><b>path</b>=<i>name</i></dt> 
<dd>Path to Freetype-compatible font including file name</dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Character encoding <br/> Default: <i>UTF-8</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.font</i> allows the user to select use of a specific text font for display of text on the graphics monitor. If the user does not specify a font when using other GRASS programs that display text, the font type <i>romans</i> is used by default.</p>
<p>The user can run this program either non-interactively or interactively. If the user specifies a font type name on the command line the program will run non-interactively. Alternately, the user can simply type <b>d.font</b> on the command line; in this case, the program will prompt the user for a display text font type.</p>
<p><b>Parameter:</b></p>
<dl> 
<dt><b>font=</b><i>name</i> </dt> 
<dd>Name of a font type, from among the font types italicized below. <br/> Default: <i>romans</i> <br/> Options: (italized) <br/> <i>cyrilc</i> Cyrillic <br/> <i>gothgbt</i> Gothic Great Britain triplex <br/> <i>gothgrt</i> Gothic German triplex <br/> <i>gothitt</i> Gothic Italian triplex <br/> <i>greekc</i> Greek complex <br/> <i>greekcs</i> Greek complex script <br/> <i>greekp</i> Greek plain <br/> <i>greeks</i> Greek simplex <br/> <i>italicc</i> Italian complex <br/> <i>italiccs</i> Italian complex small <br/> <i>italict</i> Italian triplex <br/> <i>romanc</i> Roman complex <br/> <i>romancs</i> Roman complex small <br/> <i>romand</i> Roman duplex <br/> <i>romanp</i> Roman plain <br/> <i>romans</i> Roman simplex <br/> <i>romant</i> Roman triplex <br/> <i>scriptc</i> Script complex <br/> <i>scripts</i> Script simplex</dd>
</dl> <h2>NOTES</h2>
<p>The font type <i>romans</i> is the fastest font type to display to the graphics monitor.</p> <h2>SEE ALSO</h2>
<p><i>d.text</i> <br/> <i>d.title</i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p>
<p><i>d.font</i> uses the public domain version of the Hershey Fonts created by Dr. A.V. Hershey while working at the U.S. National Bureau of Standards.</p> <h2>SOURCE CODE</h2>
<p>Available at: d.font source code (history)</p>
<p>Latest change: Monday Feb 24 16:07:55 2025 in commit: 4ab71fd34113b347c3c86c736cd82ca0f6be1d4b</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
