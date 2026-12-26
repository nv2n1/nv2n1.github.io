---

title: "gxditview(1)"
name: "gxditview"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gxditview/"
description: "gxditview – display troff output in X11"
---

<p>gxditview - display <i>troff</i> output in X11</p> <h2>Synopsis</h2>
<table> <tr> <td><code>gxditview</code></td> <td>[<i>X-toolkit-option</i> ...] [<b>-backingStore </b><i>backing-store-type</i>] [<b>-filename </b><i>file</i>] [<b>-page </b><i>page-number</i>] [<b>-printCommand </b><i>command</i>] [<b>-resolution </b><i>resolution</i>] <i>file</i></td> </tr>
</table><table> <tr> <td><code>gxditview</code></td> <td><b>-help</b></td> </tr>
</table><table> <tr> <td><code>gxditview</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>gxditview</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>gxditview</code></td> <td><b>-version</b></td> </tr>
</table><table> <tr> <td><code>gxditview</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>gxditview</i> renders the output of GNU <i>troff</i> to an X11 display. It uses the standard X11 fonts, which are rendered by the X server.</p>
<p>The output of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) is in a page description language documented in <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5). Normally, users do not observe this output because the <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) wrapper automatically runs an output driver to interpret it; <i>groff</i>'s <b>-Z</b> option leaves it on the standard output stream instead. It can be viewed by explicitly calling “<b>gxditview</b> <i>file</i>”. If the <i>file</i> operand is “<b>-</b>”, <i>gxditview</i> will read the standard input stream; <i>file</i> cannot be omitted. GNU <i>troff</i>'s page description language is device-independent but not device-agnostic. <i>gxditview</i> can view it for all typesetter devices, but the quality is device-dependent. <i>gxditview</i> will not display output for terminal (<i>nroff</i>) devices.</p>
<p>The best results are achieved with the <b>X</b>* devices for <i>troff</i>'s <b>-T</b> option, of which there are four: <b>-TX75</b>, <b>-TX75-12</b>, <b>-TX100</b>, and <b>-TX100-12</b>. They differ by the X resolution (75 or 100 dots per inch) and the base point size (10 or 12 points). They are especially built for <i>gxditview</i>. When using one of these, <i>troff</i> generates output for this device and calls <i>gxditview</i> automatically for viewing.</p>
<p><b>-X</b> produces good results only with <b>-Tps</b>, <b>-TX75</b>, <b>-TX75-12</b>, <b>-TX100</b>, and <b>-TX100-12</b>. The default resolution for previewing <b>-Tps</b> output is 75dpi; this can be changed with the <b>-resolution</b> option.</p>
<p>While <i>gxditview</i> is running, the left mouse button brings up a menu with several entries.</p>
<dl> 
<dt><b>Next Page</b></dt> 
<dd>Display the next page.</dd> 
<dt><b>Previous Page</b></dt> 
<dd>Display the previous page.</dd> 
<dt><b>Select Page</b></dt> 
<dd>Collect a page number from a dialog box and render it.</dd> 
<dt><b>Print</b></dt> 
<dd>Collect a command from a dialog box and use it to print <i>troff</i> output. The default command initially displayed is controlled by the <b>printCommand</b> application resource, and by the <b>-printCommand</b> option.</dd> 
<dt><b>Open</b></dt> 
<dd>Collect a file name from a dialog box and render it. The named file should contain <i>troff</i> output. If the file name starts with a bar or pipe symbol, “<b>|</b>” it will be interpreted as a command from which to read.</dd> 
<dt><b>Quit</b></dt> 
<dd>Exit from <b>gxditview</b>.</dd>
</dl>
<p>The menu entries correspond to actions with similar but not identical names, which can also be accessed with keyboard accelerators. The <i>n</i>, <i>Space</i>, <i>Return</i>, and <i>Next</i> (<i>PgDn</i>) keys are bound to the <b>NextPage</b> action. The <i>p</i>, <i>b</i>, <i>BackSpace</i>, <i>Delete</i>, and <i>Prior</i> (<i>PgUp</i>) keys are bound to the <b>PreviousPage</b> action. The <i>p</i> key with any modifier (Shift, Control, Alt, or Meta) is bound to the <b>Print</b> action. The <i>g</i> key is bound to the <b>SelectPage</b> action. The <i>o</i> key is bound to the <b>OpenFile</b> action. The <i>q</i> key is bound to the <b>Quit</b> action. The <i>r</i> key is bound to a <b>Rerasterize</b> action which rereads the current file, and redisplays the current page; if the current file is a command, the command will be re-executed. Vertical scrolling can be done with the <i>k</i> and <i>j</i> keys; horizontal scrolling is bound to the <i>h</i> and <i>l</i> keys. The arrow keys (<i>up</i>, <i>down</i>, <i>left</i>, and <i>right</i>) are also bound to the obvious scrolling actions.</p>
<p>The <b>paperlength</b> and <b>paperwidth</b> commands in the <i>DESC</i> file describing a <i>groff</i> output device specify the length and width in basic units of the virtual page displayed by <i>gxditview</i>; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</p> <h3>X defaults</h3>
<p>This program uses the <i>Dvi</i> widget from the X Toolkit. It understands all of the core resource names and classes as well as:</p>
<dl> 
<dt><b>width </b>(class <b>Width</b>)</dt> 
<dd>Specifies the width of the window.</dd> 
<dt><b>height </b>(class <b>Height</b>)</dt> 
<dd>Specifies the height of the window.</dd> 
<dt><b>foreground </b>(class <b>Foreground</b>)</dt> 
<dd>Specifies the default foreground color.</dd> 
<dt><b>font </b>(class <b>Font</b>)</dt> 
<dd>Specifies the font to be used for error messages.</dd> 
<dt><b>fontMap </b>(class <b>FontMap</b>)</dt> 
<dd>Specifies the mapping from <i>groff</i> font names to X font names. This must be a string containing a sequence of lines. Each line contains two whitespace-separated fields: the <i>groff</i> font name is first, and the XLFD (X Logical Font Description) second. The default is shown in subsection “Default font map” below.</dd>
</dl> <h3>Default font map</h3>
<p>XLFDs are long and unwieldy, so some lines are shown broken and indented below.</p>

<pre>TR  -adobe-times-medium-r-normal--*-100-*-*-*-*-iso8859-1\n\
TI  -adobe-times-medium-i-normal--*-100-*-*-*-*-iso8859-1\n\
TB  -adobe-times-bold-r-normal--*-100-*-*-*-*-iso8859-1\n\
TBI -adobe-times-bold-i-normal--*-100-*-*-*-*-iso8859-1\n\
CR  -adobe-courier-medium-r-normal--*-100
        -*-*-*-*-iso8859-1\n\
CI  -adobe-courier-medium-o-normal
        --*-100-*-*-*-*-iso8859-1\n\
CB  -adobe-courier-bold-r-normal--*-100-*-*-*-*-iso8859-1\n\
CBI -adobe-courier-bold-o-normal--*-100-*-*-*-*-iso8859-1\n\
HR  -adobe-helvetica-medium-r-normal
        --*-100-*-*-*-*-iso8859-1\n\
HI  -adobe-helvetica-medium-o-normal
        --*-100-*-*-*-*-iso8859-1\n\
HB  -adobe-helvetica-bold-r-normal
        --*-100-*-*-*-*-iso8859-1\n\
HBI -adobe-helvetica-bold-o-normal
        --*-100-*-*-*-*-iso8859-1\n\
NR  -adobe-new century schoolbook-medium-r-normal--*-100
        -*-*-*-*-iso8859-1\n\
NI  -adobe-new century schoolbook-medium-i-normal--*-100
        -*-*-*-*-iso8859-1\n\
NB  -adobe-new century schoolbook-bold-r-normal--*-100
        -*-*-*-*-iso8859-1\n\
NBI -adobe-new century schoolbook-bold-i-normal--*-100
        -*-*-*-*-iso8859-1\n\
S   -adobe-symbol-medium-r-normal--*-100
        -*-*-*-*-adobe-fontspecific\n\
SS  -adobe-symbol-medium-r-normal--*-100
        -*-*-*-*-adobe-fontspecific\n\
</pre><h2>Options</h2>
<p><b>-help</b> and <b>--help</b> display a usage message, while <b>-v</b>, <b>-version</b>, and <b>--version</b> show version information; all exit afterward.</p>
<p><i>gxditview</i> accepts all of the standard X Toolkit command-line options along with the additional options listed below.</p>
<dl> 
<dt><b>-page</b></dt> 
<dd>This option specifies the page number of the document to be displayed.</dd> 
<dt><b>-backingStore </b><i>backing-store-type</i></dt> 
<dd>Because redisplay of the rendered <i>troff</i> output can take a perceiptible amount of time, this option causes the server to save the window contents so that when it is scrolled around the viewport, the window is painted from contents saved in backing store. <i>backing-store-type</i> can be one of <b>Always</b>, <b>WhenMapped</b> or <b>NotUseful</b>.</dd> 
<dt><b>-printCommand </b><i>command</i></dt> 
<dd>The default command displayed in the dialog box for the <b>Print</b> menu entry will be <i>command</i>.</dd> 
<dt><b>-resolution </b><i>res</i></dt> 
<dd><i>troff</i> output file will be displayed at a resolution of <i>res</i> dots per inch, unless the <i>DESC</i> file contains the <b>X11</b> directive, in which case the device resolution will be used. This corresponds to the <i>Dvi</i> widget's <b>resolution</b> resource. The default is <b>75</b>.</dd> 
<dt><b>-filename </b><i>string</i></dt> 
<dd>The default file name displayed in the dialog box for the <b>Open</b> menu entry will be <i>string</i>. This can be either a file name, or a command starting with “<b>|</b>”.</dd>
</dl>
<p>The following standard X Toolkit command-line arguments are commonly used with <i>gxditview</i>.</p>
<dl> 
<dt><b>-bg </b><i>color</i></dt> 
<dd>This option specifies the color to use for the background of the window. The default is “<b>white</b>”.</dd> 
<dt><b>-bd </b><i>color</i></dt> 
<dd>This option specifies the color to use for the border of the window. The default is “<b>black</b>”.</dd> 
<dt><b>-bw </b><i>number</i></dt> 
<dd>This option specifies the width in pixels of the border surrounding the window.</dd> 
<dt><b>-fg </b><i>color</i></dt> 
<dd>This option specifies the color to use for displaying text. The default is “<b>black</b>”.</dd> 
<dt><b>-fn </b><i>font</i></dt> 
<dd>This option specifies the font to be used for displaying widget text. The default is “<b>fixed</b>”.</dd> 
<dt><b>-rv</b></dt> 
<dd>This option indicates that reverse video should be simulated by swapping the foreground and background colors.</dd> 
<dt><b>-geometry </b><i>geometry</i></dt> 
<dd>This option specifies the preferred size and position of the window.</dd> 
<dt><b>-display </b><i>host</i><b>:</b><i>display</i></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-xrm </b><i>resourcestring</i></dt> 
<dd>This option specifies a resource string to be used.</dd>
</dl> <h2>Exit status</h2>
<p><i>gxditview</i> exits with status <b>0</b> on successful operation, and status <b>2</b> if the program cannot interpret its command-line arguments.</p> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_FONT_PATH</i></dt> 
<dd>A list of directories in which to seek the selected output device's directory of device and font description files. See <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/etc/X11/app-defaults/GXditview</i></dt> 
 
<dt><i>/etc/X11/app-defaults/GXditview-color</i></dt> 
<dd>define X application defaults for <i>gxditview</i>. Users can override these values in the <i>.Xdefaults</i> file, normally located in the user's home directory. See <i><a href="/docs/linux/man/1-appres/">appres</a></i>(1) and <i><a href="/docs/linux/man/1-xrdb/">xrdb</a></i>(1).</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX100/DESC</i></dt> 
<dd>describes the <b>X100</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX100/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>X100</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX100-12/DESC</i></dt> 
<dd>describes the <b>X100-12</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX100-12/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>X100-12</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX75/DESC</i></dt> 
<dd>describes the <b>X75</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX75/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>X75</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX75-12/DESC</i></dt> 
<dd>describes the <b>X75-12</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devX75-12/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>X75-12</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/X.tmac</i></dt> 
<dd>defines macros for use with the <b>X100</b>, <b>X100-12</b>, <b>X75</b>, and <b>X75-12</b> output devices. It is automatically loaded by <i>troffrc</i> when any of those output devices is selected.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/Xps.tmac</i></dt> 
<dd>sets up <i>troff</i> to use <i>gxditview</i> as a previewer for device-independent output targeting the <b>ps</b> output device. It is automatically loaded by <i>troffrc</i> when <i>troff</i> is given the options <b>-X</b> and <b>-Tps</b>.</dd>
</dl> <h2>Examples</h2>
<p>The following command views this man page with a base point size of 12.</p> 
<pre>groff -TX100-12 -man gxditview.1
</pre> <p>The quality of the result depends mainly on the chosen point size and display resolution; for rapid previewing, however, something like</p> <pre>groff -X -P-resolution -P100 <i>document</i>
</pre><p>yields acceptable results.</p><h2>Authors</h2>
<p><i>gxditview</i> and its predecessor <i>xditview</i> were written by Keith Packard (MIT X Consortium), Richard L. Hyde (Purdue), David Slattengren (Berkeley), Malcolm Slaney (Schlumberger Palo Alto Research), Mark Moraes (University of Toronto), and James Clark.</p>
<p>This program is derived from <i>xditview</i>; portions of <i>xditview</i> originated in <i>xtroff</i>, which was derived from <i>suntroff</i>.</p> <h2>See also</h2>
<p><a href="https://www.x.org/releases/X11R7.6/doc/xorg-docs/specs/XLFD/xlfd.html">“X Logical Font Description Conventions”</a>, by Jim Flowers and Stephen Gildea.</p>
<p><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-xrdb/">xrdb</a></i>(1), <i><a href="/docs/linux/man/1-xditview/">xditview</a></i>(1), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)</p>
