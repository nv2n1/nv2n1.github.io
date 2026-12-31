---

title: "xditview(1)"
name: "xditview"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xditview/"
description: "xditview – display ditroff output"
---

<p>xditview – display ditroff output</p> <h2>SYNOPSIS</h2>
<pre><code>xditview [ -toolkitoption ... ] [ -option ... ] [ filename ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xditview</i> program displays <i>ditroff</i> output on an X display. It uses no special metrics and automatically converts the printer coordinates into screen coordinates; using the user-specified screen resolution, rather than the actual resolution so that the appropriate fonts can be found. If ``<b>-</b>'' is given as the <i>filename,</i> <i>xditview</i> reads from standard input. If ``<b>|</b>'' is the first character of <i>filename,</i> <i>xditview</i> forks <i>sh</i> to run the rest of the ``file name'' and uses the standard output of that command.</p> <h2>OPTIONS</h2>
<p><i>Xditview</i> accepts all of the standard X Toolkit command line options along with the additional options listed below:</p>
<dl> 
<dt><b>-page <i>page-number</i></b></dt> 
<dd>This option specifies the page number of the document to be displayed at start up time.</dd> 
<dt><b>-resolution <i>screen-resolution</i></b></dt> 
<dd>This specifies the desired screen resolution to use; fonts will be opened by requesting this resolution field in the XLFD names.</dd> 
<dt><b>-noPolyText</b></dt> 
<dd>Some X servers incorrectly implement PolyText with multiple strings per request. This option suppresses the use of this feature in <i>xditview.</i></dd> 
<dt><b>-backingStore <i>backing-store-type</i></b></dt> 
<dd>Redisplay can take up to a second or so; this option causes the server to save the window contents so that when it is scrolled around the viewport, the window is painted from contents saved in backing store. <i>backing-store-type</i> can be one of <b>Always</b>, <b>WhenMapped</b> or <b>NotUseful</b>.</dd>
</dl>
<p>The following standard X Toolkit command line arguments are commonly used with <i>xditview:</i></p>
<dl> 
<dt><b>-bg <i>color</i></b></dt> 
<dd>This option specifies the color to use for the background of the window. The default is <i>white</i>.</dd> 
<dt><b>-bd <i>color</i></b></dt> 
<dd>This option specifies the color to use for the border of the window. The default is <i>black</i>.</dd> 
<dt><b>-bw <i>number</i></b></dt> 
<dd>This option specifies the width in pixels of the border surrounding the window.</dd> 
<dt><b>-fg <i>color</i></b></dt> 
<dd>This option specifies the color to use for displaying text. The default is <i>black</i>.</dd> 
<dt><b>-fn <i>font</i></b></dt> 
<dd>This option specifies the font to be used for displaying widget text. The default is <i>fixed</i>.</dd> 
<dt><b>-rv</b></dt> 
<dd>This option indicates that reverse video should be simulated by swapping the foreground and background colors.</dd> 
<dt><b>-geometry <i>geometry</i></b></dt> 
<dd>This option specifies the preferred size and position of the window.</dd> 
<dt><b>-display <i>host</i>:<i>display</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-xrm <i>resourcestring</i></b></dt> 
<dd>This option specifies a resource string to be used.</dd>
</dl> <h2>X DEFAULTS</h2>
<p>This program uses a <i>Dvi</i> widget. It understands all of the core resource names and classes as well as:</p>
<dl> 
<dt><b>width (<i>class</i><b> Width)</b></b></dt> 
<dd>Specifies the width of the window.</dd> 
<dt><b>height (<b>class</b><b> Height)</b></b></dt> 
<dd>Specifies the height of the window.</dd> 
<dt><b>foreground (<b>class</b><b> Foreground)</b></b></dt> 
<dd>Specifies the default foreground color.</dd> 
<dt><b>font (<b>class</b><b> Font)</b></b></dt> 
<dd>Specifies the font to be used for error messages.</dd> 
<dt><b>FontMap (<b>class</b><b> FontMap)</b></b></dt> 
<dd>To associate the <i>ditroff</i> fonts with appropriate X fonts, this string resource contains a set of new-line separated specifications, each of which consists of a ditroff name, some white space and an XLFD pattern with * characters in appropriate places to allow all sizes to be listed. The default fontMap is: <pre>R	-*-times-medium-r-normal--*-*-*-*-*-*-iso8859-1\n\
I	-*-times-medium-i-normal--*-*-*-*-*-*-iso8859-1\n\
B	-*-times-bold-r-normal--*-*-*-*-*-*-iso8859-1\n\
F	-*-times-bold-i-normal--*-*-*-*-*-*-iso8859-1\n\
BI	-*-times-bold-i-normal--*-*-*-*-*-*-iso8859-1\n\
C	-*-courier-medium-r-normal--*-*-*-*-*-*-iso8859-1\n\
CO	-*-courier-medium-o-normal--*-*-*-*-*-*-iso8859-1\n\
CB	-*-courier-bold-r-normal--*-*-*-*-*-*-iso8859-1\n\
CF	-*-courier-bold-o-normal--*-*-*-*-*-*-iso8859-1\n\
H	-*-helvetica-medium-r-normal--*-*-*-*-*-*-iso8859-1\n\
HO	-*-helvetica-medium-o-normal--*-*-*-*-*-*-iso8859-1\n\
HB	-*-helvetica-bold-r-normal--*-*-*-*-*-*-iso8859-1\n\
HF	-*-helvetica-bold-o-normal--*-*-*-*-*-*-iso8859-1\n\
N	-*-new century schoolbook-medium-r-normal--*-*-*-*-*-*-iso8859-1\n\
NI	-*-new century schoolbook-medium-i-normal--*-*-*-*-*-*-iso8859-1\n\
NB	-*-new century schoolbook-bold-r-normal--*-*-*-*-*-*-iso8859-1\n\
NF	-*-new century schoolbook-bold-i-normal--*-*-*-*-*-*-iso8859-1\n\
A	-*-charter-medium-r-normal--*-*-*-*-*-*-iso8859-1\n\
AI	-*-charter-medium-i-normal--*-*-*-*-*-*-iso8859-1\n\
AB	-*-charter-bold-r-normal--*-*-*-*-*-*-iso8859-1\n\
AF	-*-charter-bold-i-normal--*-*-*-*-*-*-iso8859-1\n\
S	-*-symbol-medium-r-normal--*-*-*-*-*-*-adobe-fontspecific\n\
S2	-*-symbol-medium-r-normal--*-*-*-*-*-*-adobe-fontspecific\n

    </pre> </dd>
</dl> <h2>USING XDITVIEW WITH DITROFF</h2>
<p>You can use any ditroff output file with <i>xditview,</i> although files which use the fonts appropriate to the fontMap will look more accurate on the screen. On servers which support scaled fonts, all requested font sizes will be accurately reflected on the screen; for servers which do not support scaled <i>xditview</i> will use the closest font from the same family.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-xrdb/">xrdb</a></i>(1), <i>ditroff</i>(1), <i>X Logical Font Description Conventions</i></p> <h2>ORIGIN</h2>
<p>Portions of this program originated in <i>xtroff which was derived</i> from <i>suntroff.</i></p> <h2>AUTHORS</h2>
<p>Keith Packard (MIT X Consortium) <br/> Richard L. Hyde (Purdue) <br/> David Slattengren (Berkeley) <br/> Malcom Slaney (Schlumberger Palo Alto Research) <br/> Mark Moraes (University of Toronto)</p>
