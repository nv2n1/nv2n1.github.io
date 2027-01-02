---
title: "xpaint(1)"
name: "xpaint"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpaint/"
description: "xpaint – Simple Paint program"
---

<p>xpaint – Simple Paint program</p> <h2>SYNOPSIS</h2>
<pre><code>xpaint [ -size WIDTHxHEIGHT ] [ -winsize WIDTHxHEIGHT ]
[ -zoom VALUE ] -8 | -12 | -24 [ -visual VISUAL ] [ -dpi DPI ]
[ -canvas ] [ -fullpopup ] [ -simplepopup ] [ -nomenubar ]
[ -screenshot ] [ -nowarn ] [ -astext ] [ -undosize VALUE ]
[ -operation NUMBER ] [ -filter FILE ] [ -proc FILE ]
[ -rcfile FILE ] [ -msgfile FILE ] [ -helpfile FILE ] [ -sharedir DIR ]
[ -encoding 0/8/16 ] [ -menufont FONT ] [ -textfont FONT ]
[ -lang LANGUAGE ] [ -twistcolor VALUE ] [ -hilitcolor VALUE ]
[ /o ] [ /c ] [ /l ] FILENAMES ...</code></pre><h2>DESCRIPTION</h2>
<p><i>XPaint</i> is a color image editing tool which features most standard paint program options, as well as advanced features such as image processing algorithms. It allows for the editing of multiple images simultaneously and supports various formats, including PPM, XBM, TIFF, JPEG, etc.</p>
<p>The functionality of XPaint is divided into a toolbox area for selecting the current paint operation and paint windows for modifying/creating images. Each paint window has access to its own color palette and set of patterns, although the paint operation in use is globally selected for all windows.</p>
<p>XPaint runs on a variety of displays. It should be noted that saving images will adapt them to the current display type (i.e. a color image loaded on a greyscale screen will be saved as a grey image).</p>
<p>There is also an extensive on-line help system available.</p> <h2>OPTIONS</h2>
<p>By default all images given on the command line are listed in the browser of preselected files, but only the first one will be displayed. The /o switch (resp. /c, /l) indicates that the next images will be opened in a graphical canvas (resp. in the clipboard, resp. again listed in the file browser).</p>
<p>In addition to being able to specify image files to open, the following options are available on the command line:</p> <dl> 
<dt><b>-size</b><i> w</i><b>x</b><i>h</i></dt> 
<dd>Default width and height for new paint canvas being opened.</dd> 
<dt><b>-winsize</b><i> w</i><b>x</b><i>h</i></dt> 
<dd>Default width and height for new canvas window being opened.</dd> 
<dt><b>-zoom</b><i> z</i></dt> 
<dd>Default zoom value of image being opened. Reduction can be obtained by specifying for example :3 or -3 which yields reduction factor 1/3. Only non zero integers and inverses of integers are allowed.</dd> 
<dt><b>-8</b></dt> 
<dd>Use an 8 bit PseudoColor visual.</dd> 
<dt><b>-12</b></dt> 
<dd>Use a 12 bit PseudoColor visual.</dd> 
<dt><b>-24</b></dt> 
<dd>Use a 24 bit TrueColor visual.</dd> 
<dt><b>-visual</b><i> VISUAL</i></dt> 
<dd>Use <i>VISUAL</i> instead of the default visual. See also the section VISUAL FORMAT below for the list of possible visual types.</dd> 
<dt><b>-dpi</b><i> DPI</i></dt> 
<dd>Use <i>DPI</i> as dpi (dot per inch) value for vector format images such as PS, PDF, SVG, and TeX, LaTeX documents. Default is 300. The option has no effect for bitmap images.</dd> 
<dt><b>-lang</b><i> LANGUAGE</i></dt> 
<dd>Use <i>LANGUAGE</i> instead of the default language set by the environment.</dd> 
<dt><b>-encoding</b><i> 0/8/16</i></dt> 
<dd>Use UTF8, or one of the usual earliers 8bit locales (or one of the rare 16bit locales). Default is 0, i.e. UTF8.</dd> 
<dt><b>-menufont</b><i> FONT</i></dt> 
<dd>Use <i>FONT</i> in the menu fonts. This should be specified according to the fontconfig library specifications. Default is <i>Liberation-10:matrix=0.85 0 0 0.9</i> , that is Liberation font with a suitable matrix scaling.</dd> 
<dt><b>-textfont</b><i> FONT</i></dt> 
<dd>Use <i>FONT</i> as default text font. This should be specified according to the fontconfig library specifications. Default is <i>Times-18</i> , that is Times at 18pt.</dd> 
<dt><b>-twistcolor</b><i> VALUE</i></dt> 
<dd>Use an hexadecimal color value <i>#PQRSTU</i> in order to indicate insensitive items in the menus through a color twist - if # is replaced with | (resp. &amp;, ^) the resulting value is an OR (resp. AND, XOR) of the specified normal color with the given hexadecimal value. When #PQRSTU is replaced by ~PQ, the option sets a transparency level instead.</dd> 
<dt><b>-hilitcolor</b><i> VALUE</i></dt> 
<dd>Use <i>VALUE</i> to modify background color for highlighted items. Use an hexadecimal value <i>#PQRSTU</i> which is either close to <i>#000000</i> or close to <i>#ffffff</i> for best results.</dd> 
<dt><b>-sharedir</b><i> DIR</i></dt> 
<dd>Use <i>DIR</i> instead of the default share directory (e.g. /usr/share/xpaint).</dd> 
<dt><b>-rcfile</b><i> FILE</i></dt> 
<dd>Load <i>FILE</i> instead of the default RC file specified at compile time. See also the section RC FILE FORMAT below.</dd> 
<dt><b>-msgfile</b><i> FILE</i></dt> 
<dd>Load <i>FILE</i> instead of the default message file specified in the app-defaults file (if any). The directory is relative to the share directory, unless FILE starts with a slash or a dot character.</dd> 
<dt><b>-helpfile</b><i> FILE</i></dt> 
<dd>Load <i>FILE</i> instead of the default help file specified in the app-defaults file (if any). The directory is relative to the share directory, unless FILE starts with a slash or a dot character.</dd> 
<dt><b>-canvas</b></dt> 
<dd>Popup an empty canvas on startup.</dd> 
<dt><b>-fullpopup</b></dt> 
<dd>This controls whether the floating canvas popup shows the whole menu from the canvas menubar.</dd> 
<dt><b>-simplepopup</b></dt> 
<dd>This controls whether the floating canvas popup just shows the edit commands.</dd> 
<dt><b>-nomenubar</b></dt> 
<dd>Do not show menu bar on top of canvas windows.</dd> 
<dt><b>-screenshot</b></dt> 
<dd>Operate xpaint in screenshot mode from start-up.</dd> 
<dt><b>-operation NUMBER</b></dt> 
<dd>Start with operation &lt;NUMBER&gt; set in tool panel.</dd> 
<dt><b>-undosize NUMBER</b></dt> 
<dd>Set undo memory limit to &lt;NUMBER&gt; (default is 1 - only one undo !)</dd> 
<dt><b>-filter FILE</b></dt> 
<dd>Define filter at start-up by using &lt;FILE&gt; as C-script.</dd> 
<dt><b>-proc FILE</b></dt> 
<dd>Define and execute procedure at start-up by using &lt;FILE&gt; as C-script.</dd> 
<dt><b>-nowarn</b></dt> 
<dd>Do not emit warnings about possible data loss due to different depth of display and image.</dd> 
<dt><b>-astext</b></dt> 
<dd>Try to load as text those files which fail to be detected as a proper image format.</dd> 
<dt><b>-help</b></dt> 
<dd>Give a summary of the available options.</dd>
</dl> <h2>TOOLBOX</h2>
<p>The toolbox window is displayed when XPaint is started. The toolbox is used to select an operation which can then be applied to any image area presented (painting window, fat bits, pattern editor, etc.). The window has a selection of painting operations (as icons) and several pull down menus.</p> <h2>PAINTING WINDOW</h2>
<p>The painting window holds a canvas area for painting the displayed image, menus for performing operations on this image, and primary and secondary color/pattern palettes along with buttons for adding to these.</p>
 <h2>VISUAL FORMAT</h2>
<p>The display visual to use may be specified using the <b>-visual</b> option. Choices for the argument are: TrueColor, PseudoColor, DirectColor, StaticColor, StaticGray, GrayScale, or the decimal visual number (from xdpyinfo). Examples:</p> <dl> 
<dt><b>-visual TrueColor</b></dt> 
 
<dt><b>-visual GrayScale</b></dt> 
 
<dt><b>-visual PseudoColor</b></dt> 
 
<dt><b>-visual 47</b></dt> 

</dl> <p>Alternatively, -8, -12, and -24 are also acceptable for specifying pseudo8, pseudo12, and truecolor24 respectively.</p>
 <h2>RC FILE FORMAT</h2>
<p>The RC file can be used to customize the color/pattern palettes. If a system-wide RC file is specified with the <b>-rcFile</b> option, that file is read first; otherwise, the defaults specified at compile time are loaded. Then, the file <b>.XPaintrc</b> is searched for first in the user's home directory and then in the current directory. Any settings specified here are appended to the one in the system-wide RC file.</p>
<p>Any time a new canvas is created, the <b>.XPaintrc</b> file is read again if it has changed.</p>
<p>The RC file can contain any of the following entries, in any order:</p>
 <dl> 
<dt><b>#</b></dt> 
<dd>or</dd> 
<dt><b>!</b></dt> 
<dd>at the start of a line initiates a comment. The rest of the line is ignored.</dd> 
<dt><b>solid</b><i> color</i></dt> 
<dd>where <i>color</i> is a color in standard X11 format (eg. <b>GoldenRod1</b>, <b>#a2b5cd</b> - see also X(1)) adds a solid color to the palette.</dd> 
<dt><b>pattern BeginData</b><i> bitmap </i><b>EndData</b></dt> 
<dd>where <i>bitmap</i> is a bitmap specification in XBM or XPM format, adds a fill pattern to the palette. <p>Note that there must be a newline after <b>BeginData</b>, and that <b>EndData</b> must appear on a line by itself.</p>  </dd> 
<dt><b>pattern</b><i> filename</i></dt> 
<dd>where <i>filename</i> is a file containing a bitmap in XBM or XPM format, also adds a pattern to the palette.</dd>
</dl> <p>The squares in the palette have a default size of 24 by 24 pixels. This can be changed by setting the <b>XPaint.patternsize</b> resource to a number between 4 and 64.</p>

 <h2>AUTHORS</h2>
<p>The original author is David Koblas, koblas@netcom.com. Around 1992, he wrote this : I am interested in how this program is used, if you find any bugs, I'll fix them; if you notice any rough spots, or think of some way in which it could be better, feel free to drop me a message.</p>
<p>Torsten Martinsen, torsten@danbbs.dk, has taken maintenance from 1996 to 2000 approximately, from version 2.2 to version 2.6.2.</p>
<p>Jean-Pierre Demailly, demailly@fourier.ujf-grenoble.fr, who started maintaining Xpaint around 1999, is to blame for any (mis)features added in version 2.5.8 and in the following releases.</p>
<p>Many people, too numerous to mention, have contributed to the development of XPaint. See ChangeLog in the source distribution for details.</p>
