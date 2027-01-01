---
title: "xpdf.real(1)"
name: "xpdf-real"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpdf-real/"
description: "xpdf – Portable Document Format (PDF) file viewer for X (xpopple)"
---

<p>xpdf – Portable Document Format (PDF) file viewer for X (xpopple)</p> <h2>SYNOPSIS</h2>
<pre><code>xpdf [options] [PDF-file [page | +dest]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xpopple</b> is a viewer for Portable Document Format (PDF) files. (These are also sometimes also called &quot;Acrobat&quot; files, from the name of Adobe's PDF software.) xpopple runs under the X Window System on UNIX.</p>
<p>xpopple uses the Poppler library to process PDF files. Poppler was originally derived from version 3 of Glyph &amp; Cog, LLC's Xpdf suite, but Poppler doesn't include the Xpdf viewer program itself. xpopple is the Xpdf program, modified to use Poppler.</p>
<p>To run xpopple, simply type:</p>

<p>xpdf file.pdf</p>
<p>where <i>file.pdf</i> is your PDF file. The file name can be followed by a number specifying the page which should be displayed first, e.g.:</p>

<p>xpdf file.pdf 18</p>
<p>You can also give a named destination, prefixed with &quot;+&quot; in place of the page number. (This is only useful with PDF files that provide named destination targets.)</p>
<p>You can also start xpdf without opening any files:</p>

<p>xpdf</p>
<p>Various compressed formats (gz, bz2, xz, and Z) are also supported, for example::</p>

<p>xpdf file.pdf.gz</p> <h2>CONFIGURATION FILE</h2>
<p>Xpdf reads a configuration file at startup. It first tries to find the user's private config file, ~/.xpdfrc. If that doesn't exist, it looks for a system-wide config file, /etc/xpdf/xpdfrc. See the <b><a href="/docs/linux/man/5-xpdfrc/">xpdfrc</a></b>(5) man page for details.</p> <h2>OPTIONS</h2>
<p>Many of the following options can be set with configuration file commands or X resources. These are listed in square brackets with the description of the corresponding command line option.</p>
<dl> 
<dt><b>-g</b><i> geometry</i></dt> 
<dd>Set the initial window geometry. (<b>-geometry</b> is equivalent.) [X resource: <b>Xpdf.geometry</b>]</dd> 
<dt><b>-title</b><i> title</i></dt> 
<dd>Set the window title. By default, the title will be &quot;xpdf: foo.pdf&quot;. [X resource: <b>Xpdf.title</b>]</dd> 
<dt><b>-cmap</b></dt> 
<dd>Install a private colormap. This is ignored on TrueColor visuals. [X resource: <b>Xpdf.installCmap</b>]</dd> 
<dt><b>-rgb</b><i> number</i></dt> 
<dd>Set the size of largest RGB cube xpdf will try to allocate. The default is 5 (for a 5x5x5 cube); set to a smaller number to conserve color table entries. This is ignored with private colormaps and on TrueColor visuals. [X resource: <b>Xpdf.rgbCubeSize</b>]</dd> 
<dt><b>-rv</b></dt> 
<dd>Set reverse video mode. This reverses the colors of everything except images. It may not always produce great results for PDF files which do weird things with color. This also causes the paper color to default to black. [X resource: <b>Xpdf.reverseVideo</b>]</dd> 
<dt><b>-papercolor</b><i> color</i></dt> 
<dd>Set the &quot;paper color&quot;, i.e., the background of the page display. This will not work too well with PDF files that do things like filling in white behind the text. [X resource: <b>Xpdf.paperColor</b>]</dd> 
<dt><b>-mattecolor</b><i> color</i></dt> 
<dd>Set the matte color, i.e., the color used for background outside the actual page area. (There is a separate setting, Xpdf.fullScreenMatteColor, for full-screen mode.) [X resource: <b>Xpdf.matteColor</b>]</dd> 
<dt><b>-z</b><i> zoom</i></dt> 
<dd>Set the initial zoom factor. A number specifies a zoom percentage, where 100 means 72 dpi. You may also specify &quot;page&quot;, to fit the page to the window size, or &quot;width&quot;, to fit the page width to the window width, or &quot;height&quot;, to fit the page height to the window height. [config file: <b>initialZoom</b>; or X resource: <b>Xpdf.initialZoom</b>]</dd> 
<dt><b>-cont</b></dt> 
<dd>Start in continuous view mode, i.e., with one vertical scroll bar for the whole document. [config file: <b>continuousView</b>]</dd> 
<dt><b>-ps</b><i> PS-file</i></dt> 
<dd>Set the default file name for PostScript output (i.e., the name which will appear in the &quot;print&quot; dialog). This can also be of the form &quot;| command&quot; to pipe the PostScript through a command. [config file: <b>psFile</b>]</dd> 
<dt><b>-paper</b><i> size</i></dt> 
<dd>Set the paper size to one of &quot;letter&quot;, &quot;legal&quot;, &quot;A4&quot;, or &quot;A3&quot;. This can also be set to &quot;match&quot;, which will set the paper size to match the size specified in the PDF file. The default paper size will be retrieved from libpaper (unless xpdf was built without libpaper, in which case the default paper size is &quot;letter&quot;). [config file: <b>psPaperSize</b>]</dd> 
<dt><b>-paperw</b><i> size</i></dt> 
<dd>Set the paper width, in points. [config file: <b>psPaperSize</b>]</dd> 
<dt><b>-paperh</b><i> size</i></dt> 
<dd>Set the paper height, in points. [config file: <b>psPaperSize</b>]</dd> 
<dt><b>-level1</b></dt> 
<dd>Generate Level 1 PostScript. The resulting PostScript files will be significantly larger (if they contain images), but will print on Level 1 printers. This also converts all images to black and white. [config file: <b>psLevel</b>]</dd> 
<dt><b>-enc</b><i> encoding-name</i></dt> 
<dd>Sets the encoding to use for text output. The <i>encoding-name</i> must be defined with the unicodeMap command (see <b><a href="/docs/linux/man/5-xpdfrc/">xpdfrc</a></b>(5)). This defaults to &quot;Latin1&quot; (which is a built-in encoding). [config file: <b>textEncoding</b>]</dd> 
<dt><b>-opw</b><i> password</i></dt> 
<dd>Specify the owner password for the PDF file. Providing this will bypass all security restrictions.</dd> 
<dt><b>-upw</b><i> password</i></dt> 
<dd>Specify the user password for the PDF file.</dd> 
<dt><b>-fullscreen</b></dt> 
<dd>Open xpdf in full-screen mode, useful for presentations.</dd> 
<dt><b>-pagecmd</b><i> command</i></dt> 
<dd>Run a shell command each time a new page is displayed, with the page number as an argument. This can be used for presentation recording. [config file: <b>pageCommand</b>]</dd> 
<dt><b>-remote</b><i> name</i></dt> 
<dd>Start/contact xpdf remote server with specified name (see the <b>REMOTE SERVER MODE</b> section below).</dd> 
<dt><b>-exec</b><i> command</i></dt> 
<dd>Execute a command (see the <b>COMMANDS</b> section below) in an xpdf remote server window (with -remote only).</dd> 
<dt><b>-reload</b></dt> 
<dd>Reload xpdf remote server window (with -remote only).</dd> 
<dt><b>-raise</b></dt> 
<dd>Raise xpdf remote server window (with -remote only).</dd> 
<dt><b>-quit</b></dt> 
<dd>Kill xpdf remote server (with -remote only).</dd> 
<dt><b>-cmd</b></dt> 
<dd>Print commands as they're executed (useful for debugging). [config file: <b>printCommands</b>]</dd> 
<dt><b>-q</b></dt> 
<dd>Don't print any messages or errors. [config file: <b>errQuiet</b>]</dd> 
<dt><b>-cfg</b><i> config-file</i></dt> 
<dd>Read <i>config-file</i> in place of ~/.xpdfrc or the system-wide config file.</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b>, <b>--help</b> and <b>-?</b> are equivalent.)</dd> 
<dt><b>-m</b><i> file1 file2 ...</i></dt> 
<dd>Open multiple pdf files: <i>file1 file2 ...</i> etc. NOTE: The list of files is terminated once an argument starting with a dash is encountered. In order to view file names starting with a dash, simply prepend &quot;./&quot;. <b>-m</b> may be used multiple times.</dd>
</dl>
<p>Several other standard X options and resources will work as expected:</p>
<dl> 
<dt><b>-display</b><i> display</i></dt> 
<dd>[X resource: <b>Xpdf.display</b>]</dd> 
<dt><b>-fg</b><i> color</i></dt> 
<dd>(<b>-foreground</b> is equivalent.) [X resource: <b>xpdf*Foreground</b>]</dd> 
<dt><b>-bg</b><i> color</i></dt> 
<dd>(<b>-background</b> is equivalent.) [X resource: <b>xpdf*Background</b>]</dd> 
<dt><b>-font</b><i> font</i></dt> 
<dd>Override the fonts used for the user interface. This uses a single X core font for all user interface elements, which is not ideal; see the <b>USER INTERFACE FONTS</b> section below for better approaches. (<b>-fn</b> is equivalent.) [X resource: <b>xpdf*font</b>]</dd>
</dl>
<p>The color and font options only affect the user interface elements, not the PDF display (the &quot;paper&quot;).</p>
<p>The following X resources do not have command line option equivalents:</p>
<dl> 
<dt><b>Xpdf.toolTipEnable</b></dt> 
<dd>Enables (if set to true) or disables (if set to false) the tool-tips on the toolbar buttons.</dd> 
<dt><b>Xpdf.fullScreenMatteColor</b></dt> 
<dd>Sets the matte color to be used in full-screen mode. The default setting is &quot;black&quot;.</dd>
</dl> <h2>OBSOLETE OPTIONS</h2>
<p>The following command line options were accepted by earlier versions of Xpdf but are no longer allowed. In most cases, this is because they control rendering options that Poppler does not support.</p>
<dl> 
<dt><b>-aa</b> yes | no</dt> 
<dd>Obsolete. Controlled the use of font anti-aliasing in the PDF rasterizer.</dd> 
<dt><b>-aaVector</b> yes | no</dt> 
<dd>Obsolete. Controlled the use of vector anti-aliasing in the PDF rasterizer.</dd> 
<dt><b>-eol</b> unix | dos | mac</dt> 
<dd>Obsolete. Set the end-of-line convention to use for text output.</dd> 
<dt><b>-freetype</b> yes | no</dt> 
<dd>Obsolete. Controlled whether FreeType was used for font rasterization.</dd> 
<dt><b>-t1lib</b> yes | no</dt> 
<dd>Obsolete. Controlled whether t1lib was used for font rasterization.</dd>
</dl> <h2>CONTROLS</h2> <h3>On-screen controls, at the bottom of the xpdf window</h3>
<dl> 
<dt><b>left/right arrow buttons</b></dt> 
<dd>Move to the previous/next page.</dd> 
<dt><b>double left/right arrow buttons</b></dt> 
<dd>Move backward or forward by ten pages.</dd> 
<dt><b>dashed left/right arrow buttons</b></dt> 
<dd>Move backward or forward along the history path.</dd> 
<dt><b>'Page' entry box</b></dt> 
<dd>Move to a specific page number. Click in the box to activate it, type the page number, then hit return.</dd> 
<dt><b>zoom popup menu</b></dt> 
<dd>Change the zoom factor (see the description of the -z option above).</dd> 
<dt><b>binoculars button</b></dt> 
<dd>Find a text string.</dd> 
<dt><b>print button</b></dt> 
<dd>Open the &quot;print&quot; dialog for generating a PostScript file. The dialog has options to set the pages to be printed and the PostScript file name. The file name can be &quot;-&quot; for stdout or &quot;| command&quot; to pipe the PostScript through a command, e.g., &quot;| lpr&quot;.</dd> 
<dt><b>'?' button</b></dt> 
<dd>Open the &quot;about&quot; dialog.</dd> 
<dt><b>link info</b></dt> 
<dd>The space between the &quot;?&quot; and &quot;Quit&quot; buttons is used to show the URL or external file name when the mouse is over a link.</dd> 
<dt><b>'Quit' button</b></dt> 
<dd>Quit xpdf.</dd>
</dl> <h3>Menu</h3>
<p>Pressing the right mouse button will post a popup menu with the following commands:</p>
<dl> 
<dt><b>Open...</b></dt> 
<dd>Open a new PDF file via a file requester.</dd> 
<dt><b>Open in new window...</b></dt> 
<dd>Create a new window and open a new PDF file via a file requester.</dd> 
<dt><b>Reload</b></dt> 
<dd>Reload the current PDF file. Note that Xpdf will reload the file automatically (on a page change or redraw) if it has changed since it was last loaded.</dd> 
<dt><b>Save as...</b></dt> 
<dd>Save the current file via a file requester.</dd> 
<dt><b>Continuous view</b></dt> 
<dd>Toggles between single page and continuous view modes.</dd> 
<dt><b>Rotate counterclockwise</b></dt> 
<dd>Rotate the page 90 degrees counterclockwise.</dd> 
<dt><b>Rotate clockwise</b></dt> 
<dd>Rotate the page 90 degrees clockwise. The two rotate commands are intended primarily for PDF files where the rotation isn't correctly specified in the file.</dd> 
<dt><b>Zoom to selection</b></dt> 
<dd>Zoom in to the currently selected rectangle.</dd> 
<dt><b>Close</b></dt> 
<dd>Close the current window. If this is the only open window, the document is closed, but the window is left open (i.e., this menu command won't quit xpdf).</dd> 
<dt><b>Quit</b></dt> 
<dd>Quit xpdf.</dd>
</dl> <h3>Outline</h3>
<p>If the PDF contains an outline (a.k.a., bookmarks), there will be an outline pane on the left side of the window. The width of the outline pane is adjustable with a vertical split bar via the knob near its bottom end.</p> <h3>Text selection</h3>
<p>Dragging the mouse with the left button held down will highlight an arbitrary rectangle. Any text inside this rectangle will be copied to the X selection buffer.</p> <h3>Links</h3>
<p>Clicking on a hyperlink will jump to the link's destination. A link to another PDF document will make xpdf load that document. A &quot;launch&quot; link to an executable program will display a dialog, and if you click &quot;OK&quot;, execute the program. URL links call an external command (see the <b>WEB BROWSERS</b> section below).</p> <h3>Panning</h3>
<p>Dragging the mouse with the middle button held down pans the window.</p> <h3>Key bindings</h3>
<dl> 
<dt><b>o</b></dt> 
<dd>Open a new PDF file via a file requester.</dd> 
<dt><b>r</b></dt> 
<dd>Reload the current PDF file. Note that Xpdf will reload the file automatically (on a page change or redraw) if it has changed since it was last loaded.</dd> 
<dt><b>s</b></dt> 
<dd>Save the current PDF file via a file requester.</dd> 
<dt><b>control-L</b></dt> 
<dd>Redraw the current page.</dd> 
<dt><b>control-W</b></dt> 
<dd>Close the current window.</dd> 
<dt><b>f</b> or <b>control-F</b> or <b>/</b></dt> 
<dd>Find a text string.</dd> 
<dt><b>control-G</b></dt> 
<dd>Find next occurrence.</dd> 
<dt><b>control-shift-G</b></dt> 
<dd>Find previous occurrence.</dd> 
<dt><b>control-P</b></dt> 
<dd>Print.</dd> 
<dt><b>n</b></dt> 
<dd>Move to the next page. Scrolls to the top of the page, unless scroll lock is turned on.</dd> 
<dt><b>p</b></dt> 
<dd>Move to the previous page. Scrolls to the top of the page, unless scroll lock is turned on.</dd> 
<dt><b>&lt;Space&gt;</b> or <b>&lt;PageDown&gt;</b></dt> 
<dd>Scroll down on the current page; if already at bottom, move to next page.</dd> 
<dt><b>&lt;Backspace&gt;</b> or <b>&lt;Delete&gt;</b> or <b>&lt;PageUp&gt;</b></dt> 
<dd>Scroll up on the current page; if already at top, move to previous page.</dd> 
<dt><b>v</b></dt> 
<dd>Move forward along the history path.</dd> 
<dt><b>b</b></dt> 
<dd>Move backward along the history path.</dd> 
<dt><b>&lt;Home&gt;</b></dt> 
<dd>Scroll to top of current page.</dd> 
<dt><b>&lt;End&gt;</b></dt> 
<dd>Scroll to bottom of current page.</dd> 
<dt><b>control-&lt;Home&gt;</b></dt> 
<dd>Scroll to first page of document.</dd> 
<dt><b>control-&lt;End&gt;</b></dt> 
<dd>Scroll to last page of document.</dd> 
<dt><b>arrows</b></dt> 
<dd>Scroll the current page.</dd> 
<dt><b>[</b></dt> 
<dd>Rotate the page 90 degrees counterclockwise.</dd> 
<dt><b>]</b></dt> 
<dd>Rotate the page 90 degrees clockwise.</dd> 
<dt><b>g</b></dt> 
<dd>Activate the page number text field (&quot;goto page&quot;).</dd> 
<dt><b>0</b></dt> 
<dd>Set the zoom factor to 125%.</dd> 
<dt><b>+</b></dt> 
<dd>Zoom in (go to the next higher zoom factor).</dd> 
<dt><b>-</b></dt> 
<dd>Zoom out (go to the next lower zoom factor).</dd> 
<dt><b>z</b></dt> 
<dd>Set the zoom factor to &quot;page&quot; (fit page to window).</dd> 
<dt><b>w</b></dt> 
<dd>Set the zoom factor to &quot;width&quot; (fit page width to window).</dd> 
<dt><b>h</b></dt> 
<dd>Set the zoom factor to &quot;height&quot; (fit page height to window).</dd> 
<dt><b>alt-C</b></dt> 
<dd>Toggle between continuous and single page view modes.</dd> 
<dt><b>alt-F</b></dt> 
<dd>Toggle full-screen mode.</dd> 
<dt><b>alt-O</b></dt> 
<dd>Toggle the outline pane between open and closed.</dd> 
<dt><b>?</b></dt> 
<dd>Open the &quot;about&quot; dialog.</dd> 
<dt><b>q</b> or <b>&lt;Escape&gt;</b></dt> 
<dd>Quit xpdf.</dd>
</dl> <h2>WEB BROWSERS</h2>
<p>If you want to run xpdf automatically from netscape or mosaic (and probably other browsers) when you click on a link to a PDF file, you need to edit (or create) the files <i>.mime.types</i> and <i>.mailcap</i> in your home directory. In <i>.mime.types</i> add the line:</p>

<p>application/pdf pdf</p>
<p>In <i>.mailcap</i> add the lines:</p>

<p># Use xpdf to view PDF files.</p>
<p>application/pdf; xpdf -q %s</p>
<p>Make sure that xpdf is on your executable search path.</p>
<p>When you click on a URL link in a PDF file, xpdf will execute the command specified by the urlCommand config file option, replacing an occurrence of &quot;%s&quot; with the URL. For example, to call netscape with the URL, add this line to your config file:</p>

<p>urlCommand &quot;netscape -remote 'openURL(%s)'&quot;</p> <h2>COMMANDS</h2>
<p>Xpdf's key and mouse bindings are user-configurable, using the bind and unbind options in the config file (see <b><a href="/docs/linux/man/5-xpdfrc/">xpdfrc</a></b>(5)). The bind command allows you to bind a key or mouse button to a sequence of one or more commands.</p> <h3>Available Commands</h3>
<p>The following commands are supported:</p>
<dl> 
<dt><b>gotoPage(</b><i>page</i><b>)</b></dt> 
<dd>Go to the specified page.</dd> 
<dt><b>gotoPageNoScroll(</b><i>page</i><b>)</b></dt> 
<dd>Go to the specified page, with the current relative scroll position.</dd> 
<dt><b>gotoDest(</b><i>dest</i><b>)</b></dt> 
<dd>Go to a named destination.</dd> 
<dt><b>gotoLastPage</b></dt> 
<dd>Go to the last page in the PDF file.</dd> 
<dt><b>gotoLastPageNoScroll</b></dt> 
<dd>Go to the last page in the PDF file, with the current relative scroll position.</dd> 
<dt><b>nextPage</b></dt> 
<dd>Go to the next page.</dd> 
<dt><b>nextPageNoScroll</b></dt> 
<dd>Go to the next page, with the current relative scroll position.</dd> 
<dt><b>prevPage</b></dt> 
<dd>Go to the previous page.</dd> 
<dt><b>prevPageNoScroll</b></dt> 
<dd>Go to the previous page, with the current relative scroll position.</dd> 
<dt><b>pageUp</b></dt> 
<dd>Scroll up by one screenful.</dd> 
<dt><b>pageDown</b></dt> 
<dd>Scroll down by one screenful.</dd> 
<dt><b>scrollLeft(</b><i>n</i><b>)</b></dt> 
<dd>Scroll left by <i>n</i> pixels.</dd> 
<dt><b>scrollRight(</b><i>n</i><b>)</b></dt> 
<dd>Scroll right by <i>n</i> pixels.</dd> 
<dt><b>scrollUp(</b><i>n</i><b>)</b></dt> 
<dd>Scroll up by <i>n</i> pixels.</dd> 
<dt><b>scrollDown(</b><i>n</i><b>)</b></dt> 
<dd>Scroll down by <i>n</i> pixels.</dd> 
<dt><b>scrollUpPrevPage(</b><i>n</i><b>)</b></dt> 
<dd>Scroll up by <i>n</i> pixels, moving to the previous page if appropriate.</dd> 
<dt><b>scrollDownNextPage(</b><i>n</i><b>)</b></dt> 
<dd>Scroll down by <i>n</i> pixels, moving to the next page if appropriate.</dd> 
<dt><b>scrollToTopEdge</b></dt> 
<dd>Scroll to the top edge of the current page, with no horizontal movement.</dd> 
<dt><b>scrollToBottomEdge</b></dt> 
<dd>Scroll to the bottom edge of the current page, with no horizontal movement.</dd> 
<dt><b>scrollToLeftEdge</b></dt> 
<dd>Scroll to the left edge of the current page, with no vertical movement.</dd> 
<dt><b>scrollToRightEdge</b></dt> 
<dd>Scroll to the right edge of the current page, with no vertical movement.</dd> 
<dt><b>scrollToTopLeft</b></dt> 
<dd>Scroll to the top-left corner of the current page.</dd> 
<dt><b>scrollToBottomRight</b></dt> 
<dd>Scroll to the bottom-right corner of the current page.</dd> 
<dt><b>goForward</b></dt> 
<dd>Move forward along the history path.</dd> 
<dt><b>goBackward</b></dt> 
<dd>Move backward along the history path.</dd> 
<dt><b>zoomPercent(</b><i>z</i><b>)</b></dt> 
<dd>Set the zoom factor to <i>z</i>%.</dd> 
<dt><b>zoomFitPage</b></dt> 
<dd>Set the zoom factor to fit-page.</dd> 
<dt><b>zoomFitWidth</b></dt> 
<dd>Set the zoom factor to fit-width.</dd> 
<dt><b>zoomFitHeight</b></dt> 
<dd>Set the zoom factor to fit-height.</dd> 
<dt><b>zoomIn</b></dt> 
<dd>Zoom in (go to the next higher zoom factor).</dd> 
<dt><b>zoomOut</b></dt> 
<dd>Zoom out (go to the next lower zoom factor).</dd> 
<dt><b>zoomToSelection</b></dt> 
<dd>Zoom in to the currently selected rectangle, if there is one.</dd> 
<dt><b>rotateCW</b></dt> 
<dd>Rotate the page 90 degrees clockwise.</dd> 
<dt><b>rotateCCW</b></dt> 
<dd>Rotate the page 90 degrees counterclockwise.</dd> 
<dt><b>setSelection(</b><i>pg</i><b>,</b><i>ulx</i><b>,</b><i>uly</i><b>,</b><i>lrx</i><b>,</b><i>lry</i><b>)</b></dt> 
<dd>Set the selection to the specified coordinates on the specified page.</dd> 
<dt><b>continuousMode</b></dt> 
<dd>Go to continuous view mode.</dd> 
<dt><b>singlePageMode</b></dt> 
<dd>Go to single-page view mode.</dd> 
<dt><b>toggleContinuousMode</b></dt> 
<dd>Toggle between continuous and single page view modes.</dd> 
<dt><b>fullScreenMode</b></dt> 
<dd>Go to full-screen mode.</dd> 
<dt><b>windowMode</b></dt> 
<dd>Go to window (non-full-screen) mode.</dd> 
<dt><b>toggleFullScreenMode</b></dt> 
<dd>Toggle between full-screen and window modes.</dd> 
<dt><b>open</b></dt> 
<dd>Open a PDF file in this window, using the &quot;open&quot; dialog.</dd> 
<dt><b>openInNewWin</b></dt> 
<dd>Open a PDF file in a new window, using the &quot;open&quot; dialog.</dd> 
<dt><b>openFile(</b><i>file</i><b>)</b></dt> 
<dd>Open a specified PDF file in this window.</dd> 
<dt><b>openFileInNewWin(</b><i>file</i><b>)</b></dt> 
<dd>Open a specified PDF file in a new window.</dd> 
<dt><b>openFileAtDest(</b><i>file</i><b>,</b><i>dest</i><b>)</b></dt> 
<dd>Open a specified PDF file in this window and go to a named destination.</dd> 
<dt><b>openFileAtDestInNewWin(</b><i>file</i><b>,</b><i>dest</i><b>)</b></dt> 
<dd>Open a specified PDF file in a new window and go to a named destination.</dd> 
<dt><b>openFileAtPage(</b><i>file</i><b>,</b><i>page</i><b>)</b></dt> 
<dd>Open a specified PDF file in this window and go to a page.</dd> 
<dt><b>openFileAtPageInNewWin(</b><i>file</i><b>,</b><i>page</i><b>)</b></dt> 
<dd>Open a specified PDF file in a new window and go to a page.</dd> 
<dt><b>reload</b></dt> 
<dd>Reload the current PDF file.</dd> 
<dt><b>saveAs</b></dt> 
<dd>Save the PDF file, using the &quot;save as&quot; dialog.</dd> 
<dt><b>redraw</b></dt> 
<dd>Redraw the window.</dd> 
<dt><b>raise</b></dt> 
<dd>Raise the window to the front.</dd> 
<dt><b>closeWindow</b></dt> 
<dd>Close the window. If this was the last open window, clear the window, but don't quit from Xpdf.</dd> 
<dt><b>closeWindowOrQuit</b></dt> 
<dd>Close the window. If this was the last open window, quit from Xpdf.</dd> 
<dt><b>run(</b><i>external-command-string</i><b>)</b></dt> 
<dd>Run an external command. The following escapes are allowed in the command string: <pre>    %f =&gt; PDF file name (or an empty string if no
          file is open)
    %b =&gt; PDF file base name, i.e., file name minus
          the extension (or an empty string if no
          file is open)
    %u =&gt; link URL (or an empty string if not over
          a URL link)
    %p =&gt; current page number (or an empty string if
          no file is open)
    %x =&gt; selection upper-left x coordinate
          (or 0 if there is no selection)
    %y =&gt; selection upper-left y coordinate
          (or 0 if there is no selection)
    %X =&gt; selection lower-right x coordinate
          (or 0 if there is no selection)
    %Y =&gt; selection lower-right y coordinate
          (or 0 if there is no selection)
    %i =&gt; page containing the mouse pointer
    %j =&gt; x coordinate of the mouse pointer
    %k =&gt; y coordinate of the mouse pointer
    %% =&gt; %
    </pre> The external command string will often contain spaces, so the whole command must be quoted in the xpdfrc file: <pre>    bind x &quot;run(ls -l)&quot;
    </pre> </dd> 
<dt><b>openOutline</b></dt> 
<dd>Open the outline pane.</dd> 
<dt><b>closeOutline</b></dt> 
<dd>Close the outline pane.</dd> 
<dt><b>toggleOutline</b></dt> 
<dd>Toggle the outline pane between open and closed.</dd> 
<dt><b>scrollOutlineDown(</b><i>n</i><b>)</b></dt> 
<dd>Scroll the outline down by <i>n</i> increments.</dd> 
<dt><b>scrollOutlineUp(</b><i>n</i><b>)</b></dt> 
<dd>Scroll the outline up by <i>n</i> increments.</dd> 
<dt><b>focusToDocWin</b></dt> 
<dd>Set the keyboard focus to the main document window.</dd> 
<dt><b>focusToPageNum</b></dt> 
<dd>Set the keyboard focus to the page number text box.</dd> 
<dt><b>find</b></dt> 
<dd>Open the &quot;find&quot; dialog.</dd> 
<dt><b>search(</b><i>key</i><b>)</b></dt> 
<dd>Search for the string <i>key</i> as if it had been entered in the &quot;find&quot; dialog.</dd> 
<dt><b>findNext</b></dt> 
<dd>Finds the next occurrence of the search string (no dialog).</dd> 
<dt><b>findPrev</b></dt> 
<dd>Finds the previous occurrence of the search string (no dialog).</dd> 
<dt><b>print</b></dt> 
<dd>Open the &quot;print&quot; dialog.</dd> 
<dt><b>about</b></dt> 
<dd>Open the &quot;about&quot; dialog.</dd> 
<dt><b>quit</b></dt> 
<dd>Quit from xpdf.</dd>
</dl>
<p>The following commands depend on the current mouse position:</p>
<dl> 
<dt><b>startSelection</b></dt> 
<dd>Start a selection, which will be extended as the mouse moves.</dd> 
<dt><b>endSelection</b></dt> 
<dd>End a selection.</dd> 
<dt><b>startPan</b></dt> 
<dd>Start a pan, which will scroll the document as the mouse moves</dd> 
<dt><b>endPan</b></dt> 
<dd>End a pan.</dd> 
<dt><b>postPopupMenu</b></dt> 
<dd>Display the popup menu.</dd> 
<dt><b>followLink</b></dt> 
<dd>Follow a hyperlink (does nothing if the mouse is not over a link).</dd> 
<dt><b>followLinkInNewWin</b></dt> 
<dd>Follow a hyperlink, opening PDF files in a new window (does nothing if the mouse is not over a link). For links to non-PDF files, this command is identical to followLink.</dd> 
<dt><b>followLinkNoSel</b></dt> 
<dd>Same as followLink, but does nothing if there is a non-empty selection. (This is useful as a mouse button binding.)</dd> 
<dt><b>followLinkInNewWinNoSel</b></dt> 
<dd>Same as followLinkInNewWin, but does nothing if there is a non-empty selection. (This is useful as a mouse button binding.)</dd>
</dl> <h3>Default Bindings</h3>
<p>The default mouse bindings are as follows:</p>
<pre>    bind mousePress1    any         startSelection
    bind mouseRelease1  any         endSelection followLinkNoSel
    bind mousePress2    any         startPan
    bind mouseRelease2  any         endPan
    bind mousePress3    any         postPopupMenu
    bind mousePress4    any         scrollUpPrevPage(16)
    bind mousePress5    any         scrollDownNextPage(16)
    bind mousePress6    any         scrollLeft(16)
    bind mousePress7    any         scrollRight(16)
</pre>
<p>The default key bindings are as follows:</p>
<pre>    bind ctrl-home      any         gotoPage(1)
    bind home           any         scrollToTopLeft
    bind ctrl-end       any         gotoLastPage
    bind end            any         scrollToBottomRight
    bind pgup           any         pageUp
    bind backspace      any         pageUp
    bind delete         any         pageUp
    bind pgdn           any         pageDown
    bind space          any         pageDown
    bind left           any         scrollLeft(16)
    bind right          any         scrollRight(16)
    bind up             any         scrollUp(16)
    bind down           any         scrollDown(16)
    bind [              any         rotateCCW
    bind ]              any         rotateCW
    bind o              any         open
    bind O              any         open
    bind r              any         reload
    bind R              any         reload
    bind s              any         saveAs
    bind S              any         saveAs
    bind f              any         find
    bind F              any         find
    bind ctrl-f         any         find
    bind /              any         find
    bind ctrl-g         any         findNext
    bind ctrl-G         any         findPrev
    bind ctrl-p         any         print
    bind n              scrLockOff  nextPage
    bind N              scrLockOff  nextPage
    bind n              scrLockOn   nextPageNoScroll
    bind N              scrLockOn   nextPageNoScroll
    bind p              scrLockOff  prevPage
    bind P              scrLockOff  prevPage
    bind p              scrLockOn   prevPageNoScroll
    bind P              scrLockOn   prevPageNoScroll
    bind v              any         goForward
    bind V              any         goForward
    bind b              any         goBackward
    bind B              any         goBackward
    bind g              any         focusToPageNum
    bind G              any         focusToPageNum
    bind 0              any         zoomPercent(125)
    bind +              any         zoomIn
    bind -              any         zoomOut
    bind z              any         zoomFitPage
    bind Z              any         zoomFitPage
    bind w              any         zoomFitWidth
    bind W              any         zoomFitWidth
    bind h              any         zoomFitHeight
    bind H              any         zoomFitHeight
    bind alt-c          any         toggleContinuousMode
    bind alt-f          any         toggleFullScreenMode
    bind alt-o          any         toggleOutline
    bind ctrl-l         any         redraw
    bind ctrl-w         any         closeWindowOrQuit
    bind ?              any         about
    bind q              any         quit
    bind Q              any         quit
    bind escape         any         quit
</pre>
<p>Previous versions of xpdf included a &quot;viKeys&quot; X resource. It is no longer available, but the following bindings are equivalent:</p>
<pre>    bind h any scrollLeft(16)
    bind l any scrollRight(16)
    bind k any scrollUp(16)
    bind j any scrollDown(16)
</pre> <h2>REMOTE SERVER MODE</h2>
<p>Xpdf can be started in remote server mode by specifying a server name (in addition to the file name and page number). For example:</p>

<p>xpdf -remote myServer file.pdf</p>
<p>If there is currently no xpdf running in server mode with the name &quot;myServer&quot;, a new xpdf window will be opened. If another command:</p>

<p>xpdf -remote myServer another.pdf 9</p>
<p>is issued, a new copy of xpdf will not be started. Instead, the first xpdf (the server) will load <i>another.pdf</i> and display page nine. If the file name is the same:</p>

<p>xpdf -remote myServer another.pdf 4</p>
<p>the xpdf server will simply display the specified page.</p>
<p>The -raise option tells the server to raise its window; it can be specified with or without a file name and page number.</p>
<p>The -quit option tells the server to close its window and exit.</p> <h2>USER INTERFACE FONTS</h2>
<p>In order to support international text in user interface elements, xpdf uses the support for UTF-8 and Xft fonts that was introduced in OpenMotif 2.3.</p>
<p>The user interface makes use of four fonts which are specified using Motif Render Tables: <b>default</b> for most text, <b>mono</b> for text in a monospaced font, and <b>helpHuge</b> and <b>helpBig</b> for headings in the &quot;about&quot; dialog. The fonts used can be customised using X resources. By default, they are configured as follows:</p>
<pre>    Xpdf*renderTable.default.fontType: FONT_IS_XFT
    Xpdf*renderTable.default.fontName: Sans-Serif
    Xpdf*renderTable.default.fontSize: 12
    Xpdf*renderTable.default.fontEncoding: iso10646-1
    Xpdf*renderTable.helpHuge.fontType: FONT_IS_XFT
    Xpdf*renderTable.helpHuge.fontName: Serif
    Xpdf*renderTable.helpHuge.fontStyle: bold
    Xpdf*renderTable.helpHuge.fontSize: 20
    Xpdf*renderTable.helpHuge.fontEncoding: iso10646-1
    Xpdf*renderTable.helpBig.fontType: FONT_IS_XFT
    Xpdf*renderTable.helpBig.fontName: Serif
    Xpdf*renderTable.helpBig.fontSize: 16
    Xpdf*renderTable.helpBig.fontEncoding: iso10646-1
    Xpdf*renderTable.mono.fontType: FONT_IS_XFT
    Xpdf*renderTable.mono.fontName: Monospace
    Xpdf*renderTable.mono.fontSize: 12
    Xpdf*renderTable.mono.fontEncoding: iso10646-1
</pre><p>If you prefer to use X core fonts, as in earlier versions of xpdf, you can specify these using conventional resources, provided that you use fonts with the &quot;iso10646-1&quot; Unicode charset:</p><pre>    Xpdf*font: -*-helvetica-medium-r-normal-*-12-*-*-*-*-*-iso10646-1
    Xpdf*XmTextField.font: -*-courier-medium-r-normal-*-12-*-*-*-*-*-iso10646-1
</pre> <h2>EXIT CODES</h2>
<p>Xpdf uses the following exit codes:</p>
<dl> 
<dt>0</dt> 
<dd>No error.</dd> 
<dt>1</dt> 
<dd>Error opening a PDF file.</dd> 
<dt>99</dt> 
<dd>Other error.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original Xpdf software and documentation are copyright 1996–2014 Glyph &amp; Cog, LLC. Modifications for Poppler support and further development were done by the Debian and Gentoo Xpdf maintainers, and by xpopple contributors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftopng/">pdftopng</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/5-xpdfrc/">xpdfrc</a></b>(5)</p>
