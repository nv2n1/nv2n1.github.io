---

title: "sxpm(1)"
name: "sxpm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sxpm/"
description: "sxpm – Show an XPM (X PixMap) file and/or convert XPM 1 or 2 files to XPM 3."
---

<p>sxpm – Show an XPM (X PixMap) file and/or convert XPM 1 or 2 files to XPM 3.</p> <h2>SYNOPSIS</h2>
<pre><code>sxpm [-d displayname] [-g geometry] [-hints] [-icon filename] [-plaid | filename | -] [-o filename | -o -] [-pcmap] [-closecolors] [-nod] [-nom] [-mono | -grey4 | -grey | -color] [-sc symbol color] [-sp symbol pixel] [-cp color pixel] [-rgb filename] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sxpm</i> program can be used to view any XPM (version 1, 2, or 3) file and/or to convert a file from XPM1 or XPM2 to XPM version 3. If <i>sxpm</i> is run with any dummy option specified, the usage is displayed. If no geometry is specified, the show window will have the size of the read pixmap. Pressing the key Q in the window will quit the program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d <i>display</i></b></dt> 
<dd>Specifies the display to connect to.</dd> 
<dt><b>-g <i>geom</i></b></dt> 
<dd>Window geometry (default is pixmap's size).</dd> 
<dt><b>-hints</b></dt> 
<dd>Set ResizeInc for window.</dd> 
<dt><b>-icon <i>filename</i></b></dt> 
<dd>Set icon to pixmap created from the file <i>filename</i>.</dd> 
<dt><b>-plaid</b></dt> 
<dd>Show the plaid pixmap which is stored as data<i>.</i></dd> 
<dt><b><i>filename</i></b></dt> 
<dd>Read from the file <i>filename</i> or from standard input if <i>filename</i> is '-'. If no input is specified sxpm reads from standard input.</dd> 
<dt><b>-o <i>filename</i></b></dt> 
<dd>Write to the file <i>filename</i> (overwrite if it already exists) and to standard output if <i>filename</i> is '-'.</dd> 
<dt><b>-mono</b></dt> 
<dd>Use the colors specified for a monochrome visual.</dd> 
<dt><b>-grey4</b></dt> 
<dd>Use the colors specified for a 4 color greyscale visual.</dd> 
<dt><b>-grey</b></dt> 
<dd>Use the colors specified for a greyscale visual.</dd> 
<dt><b>-color</b></dt> 
<dd>Use the colors specified for a color visual.</dd> 
<dt><b>-pcmap</b></dt> 
<dd>Use a private colormap.</dd> 
<dt><b>-closecolors</b></dt> 
<dd>Try to use &quot;close colors&quot; before reverting to other visuals.</dd> 
<dt><b>-nod</b></dt> 
<dd>Do not display the pixmap in a window. (Useful when using as converter)</dd> 
<dt><b>-nom</b></dt> 
<dd>Do not use the clipmask if there is any.</dd> 
<dt><b>-sc <i>symbol colorname</i></b></dt> 
<dd>Override default color to <i>symbol</i> to <i>colorname</i>.</dd> 
<dt><b>-sp <i>symbol pixelvalue</i></b></dt> 
<dd>Override default color to <i>symbol</i> to <i>pixelvalue</i>.</dd> 
<dt><b>-cp <i>colorname pixelvalue</i></b></dt> 
<dd>Override default color to <i>colorname</i> to <i>pixelvalue</i>.</dd> 
<dt><b>-rgb <i>filename</i></b></dt> 
<dd>Search color names in the file <i>filename</i> and write them out instead of the rgb values.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose - to print out extensions (stderr).   </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>Some window managers may not accept a pixmap which is not a bitmap as icon because this does not respect ICCCM, many of the well known ones will accept it though.</p>
 <h2>AUTHOR</h2>
<p>Arnaud Le Hors (lehors@sophia.inria.fr) <br/> Bull Research France <br/> Copyright (C) 1989-95 by Groupe Bull.</p>
