---

title: "viewfax(1)"
name: "viewfax"
section: "1"
letter: "v"
url: "/docs/linux/man/1-viewfax/"
description: "viewfax – display fax files in an X11 window"
---

<p>viewfax – display fax files in an X11 window</p> <h2>SYNOPSIS</h2>
<pre><code>viewfax [-fnluirvW24] [-hheight] [-wwidth] [-zzoom] [-ddisplay] [-gwxh+x+y] [-bbell] [-mmemory] filename...</code></pre><h2>DESCRIPTION</h2>
<p><b>viewfax</b> displays one or more fax files in an X11 window. The input files may be either raw, single-page faxes received by a fax modem with a program such as <b>mgetty(1),</b> or tiff files such as those used by <b>hylafax.</b> The first (or only) page of &quot;PC-Research&quot;-style (DigiFAX) files produced by the <b>ghostscript</b> dfaxhigh or dfaxlow drivers can also be displayed.</p>
<p>Input files using any common fax encoding such as group 3 (1 and 2 dimensional) and group 4 can be displayed.</p>
<p>The fax images are rendered at full resolution and then successively scaled down by a linear factor of 2 prior to display, until they fit on the screen. The display can be controlled interactively using mouse and keyboard commands. The left mouse button expands the image by a factor of two and the right button reduces it by the same factor. If the image is bigger than the available window size, the middle mouse button can be used to reposition it within the window. Hold down the middle button while dragging the image to its new position.</p>
<p>If the mouse has a scroll-wheel it can be used to move an oversized image vertically. With the shift key depressed, the wheel scrolls through the pages. The shift sense is inverted if <b>viewfax</b> is started with <b>-W</b> on the command-line.</p>
<p>Further interaction is controlled by single-key commands:</p>
<dl> 
<dt><b>h or Help</b></dt> 
<dd>displays a page of help information. Type 'q' to return to the original document.</dd> 
<dt><b>p or Prior or PgUP or - or BackSpace</b></dt> 
<dd>displays the previous page from the command-line list.</dd> 
<dt><b>n or Next or PgDn or + or space</b></dt> 
<dd>displays the next page from the command-line list.</dd> 
<dt><b>Shift HOME</b></dt> 
<dd>displays the first page from the command-line list.</dd> 
<dt><b>Shift END</b></dt> 
<dd>displays the last page from the command-line list.</dd> 
<dt><b>z</b></dt> 
<dd>zoom in (same as right mouse button).</dd> 
<dt><b>Shift Z</b></dt> 
<dd>zoom out (same as left mouse button).</dd> 
<dt><b>u</b></dt> 
<dd>turns the image upside down, which is useful if the fax was originally fed the wrong way into the machine.</dd> 
<dt><b>Shift U</b></dt> 
<dd>turns this and all following pages upside down.</dd> 
<dt><b>l</b></dt> 
<dd>turns the image through 90 degrees, to view landscape text.</dd> 
<dt><b>Shift L</b></dt> 
<dd>turns this and all following pages sideways.</dd> 
<dt><b>m</b></dt> 
<dd>produce a left/right mirror image of the page.</dd> 
<dt><b>Shift M</b></dt> 
<dd>mirror this and all following pages.</dd> 
<dt><b>cursor arrows</b></dt> 
<dd>reposition the displayed image if it exceeds the window size.</dd> 
<dt><b>HOME</b></dt> 
<dd>repositions so that the top left corner is visible.</dd> 
<dt><b>END</b></dt> 
<dd>makes the bottom right corner visible.</dd> 
<dt><b>Print</b></dt> 
<dd>if the environment variable VIEWFAX_PRINT is defined, the current page is printed. All pages are printed with Shift Print.</dd> 
<dt><b>e</b></dt> 
<dd>if the environment variable VIEWFAX_EDIT is defined, the current page is passed to the editor. All input files can be edited with Shift e.</dd> 
<dt><b>q</b></dt> 
<dd>terminates the program.</dd> 
<dt><b>Shift Q</b></dt> 
<dd>terminates the program with non-zero exit status. Can be used to abort a shell script, e.g. when the user is previewing an outbound fax and decides not to send it.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>viewfax</b> is designed to &quot;do the right thing&quot; when given just a filename. Special cases can be handled with the following options. (Note that tiff-files contain a header which overrides the <b>-f, -n, -h, -w, -l,</b> <b>-m, </b>and <b>-u </b>flags.)</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>indicates that raw input files are fine resolution (7.7 lines/mm) faxes. This is the default unless the filename begins with &quot;fn&quot;. Tiff and &quot;PC-Research&quot; (DigiFAX) files are self-specifying.</dd> 
<dt><b>-n</b></dt> 
<dd>indicates that raw input files are normal resolution (3.85 lines/mm) faxes. Each fax line is duplicated in the displayed image to give approximately equal vertical and horizontal scales.</dd> 
<dt><b>-h<i>height</i></b></dt> 
<dd>specifies the number of fax lines. If this option is missing, <b>viewfax</b> counts the number of lines in the input file.</dd> 
<dt><b>-w<i>width</i></b></dt> 
<dd>specifies the number of pixels in each scan-line. The default value is 1728.</dd> 
<dt><b>-l</b></dt> 
<dd>display in landscape mode.</dd> 
<dt><b>-u</b></dt> 
<dd>turn the image upside down.</dd> 
<dt><b>-i</b></dt> 
<dd>invert pixels (black/white).</dd> 
<dt><b>-b</b></dt> 
<dd>preferred warning style: 'a' for audible bell (console beep), 'v' for visible bell (flash the window), 'n' for neither. 'v' is the default.</dd> 
<dt><b>-d or -display</b></dt> 
<dd>use specified X server</dd> 
<dt><b>-g or -geometry</b></dt> 
<dd>the preferred size and position of the window, specified as <i>width</i>x<i>height</i>+<i>x</i>+<i>y</i>. If a position is given (x and y values), <b>viewfax</b> asks the window manager to place the window there. The initial size of the window is constrained to be at most <i>width</i>x<i>height</i>. <p>If the window is subsequently resized due to the user zooming in or out, the geometry is taken as a constraint on the screen area which may be used by <b>viewfax.</b></p> <p>If you do not supply a geometry value, everything works fine with ICCCM-compliant window managers like <b>olwm, mwm, twm, </b>and <b>tvtwm</b>. When fully zoomed out the <b>viewfax</b> window will occupy the entire screen.</p> <p>Users of <b>fvwm</b> will notice that the title bar and left border are moved off screen when <b>viewfax</b> repositions the window to (0,0). A workaround is to use -geometry +5+23 when using <b>fvwm.</b> The proper fix would be for someone to update the routine HandleConfigureRequest() in fvwm/events.c to correspond to the code in twm/events.c.</p> </dd> 
<dt><b>-m<i>memory limit</i></b></dt> 
<dd>each page is kept in memory after being fetched and expanded, which saves time if the user returns to it in the same session. To prevent viewfax from using all the available swap space, a limit is placed on the total size of cached images. This defaults to 4 MBytes, enough for about 6 typical pages. If the memory limit is exceeded, old images are discarded and must be reloaded from disk if the user returns to them. The operation of this mechanism is transparent apart from the occasional delays due to reloading. The value specified on the command line can be suffixed <b>k</b> or <b>m</b> for kilo- or megabytes.</dd> 
<dt><b>-r</b></dt> 
<dd>the bit order of the bytes in the input file is reversed. The fax specification deals only with serial data transmission. Modem manufacturers have to decide whether the first bit received should be placed in the most significant or the least significant position in a byte. The consensus is to pack most significant first, but the -r flag is available to deal with the opposite order.</dd> 
<dt><b>-v</b></dt> 
<dd>produce some informative messages (verbose mode).</dd> 
<dt><b>-z<i>zoom</i></b></dt> 
<dd>specifies an initial zoom factor. A full-scale fax will usually not fit on the screen. If the <b>-z</b> option is not specified, <b>viewfax</b> scales the image by a power of 2 such that it is fully visible at a reduced size. The user can then use the mouse buttons (see above) to view expanded portions of the image.</dd> 
<dt><b>-2</b></dt> 
<dd>Assume that raw input files use group 3 two dimensional coding.</dd> 
<dt><b>-4</b></dt> 
<dd>Assume that raw input files use group 4 coding. The number of fax lines (-h option) is required in this case.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>VIEWFAX_PRINT</b></dt> 
<dd>Defines a command that will print one or more fax pages.  </dd> 
<dt><b>VIEWFAX_EDIT</b></dt> 
<dd>Defines a command that will calls an editor on one or more fax pages.  </dd>
</dl>
<p>These two variables are optional. If a variable is undefined, the corresponding keyboard command is ignored. If the variable is defined, it should contain the name of a command or executable script that performs the desired function. The command should process a single page if called with a -p <i>page-number</i> argument. Alternatively, if can be called with just a list of filenames, meaning that all pages should be processed.</p>
<p>Here is an oversimplified example of a print command. Note that it assumes that the format is tiff and will fail when handed a raw fax file.</p>
<pre>  VIEWFAX_PRINT=printfax
 
  /usr/local/bin/printfax:
  #!/bin/sh
  case &quot;$1&quot; in
  -p) shift
      dopt=`expr $1 - 1`
      shift
      tiff2ps -d ${dopt} -2 -h 11.69 -w 8.27 &quot;$1&quot; | lp
      ;;
  *)  tiff2ps -2 -h 11.69 -w 8.27 &quot;$*&quot; | lp
      ;;
  esac</pre>
 <h2>SEE ALSO</h2>
<p><b>mgetty</b> (http://alpha.greenie.net/mgetty/) controls data/fax/voice modems.</p>
<p><b>hylafax</b> (http://www.hylafax.org/) is a full-function fax client/server system.</p>
<p><b><a href="/docs/linux/man/1-g3topbm/">g3topbm</a>(1)</b> and <b><a href="/docs/linux/man/1-xv/">xv</a>(1)</b> can be used in a pipeline to view faxes. This will usually be slower than using <b>viewfax,</b> but <b>xv</b> has many capabilities for manipulating the image and saving it in other formats.</p>
<p><b>faxview.tcl,</b> (ftp://ftp.leo.org/pub/comp/os/unix/networking/mgetty/faxview.tcl.gz) a simple dialog for viewing FAX messages by Ralph Schleicher (rs@purple.in-ulm.de). This is a useful tool which provides a file menu from which incoming faxes can be selected for display with <b>viewfax.</b></p>

<p>CCITT (now ITU) Recommendation T.4, <i>Standardization of Group 3 Facsimile Apparatus for Document</i> <i>Transmission.</i></p>
<p>CCITT (now ITU) Recommendation T.6, <i>Facsimile Coding Schemes and Coding Control Functions for Group 4</i> <i>Facsimile Apparatus.</i></p> <h2>BUGS</h2>
<p>The user interface does not comply with any known style guide. <br/> The help text looks moth-eaten because it is encoded as a fax. This avoids dealing with X11 fonts. <br/> The program does not refer to the X resources database.</p> <h2>AUTHOR</h2>
<p>Frank D. Cringle (fdc@cliwe.ping.de).</p>
