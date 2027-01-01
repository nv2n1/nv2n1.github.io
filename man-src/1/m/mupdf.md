---

title: "mupdf(1)"
name: "mupdf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mupdf/"
description: "mupdf – MuPDF is a lightweight PDF viewer written in portable C"
---

<p>mupdf – MuPDF is a lightweight PDF viewer written in portable C</p>
 <h2>SYNOPSIS</h2>
<pre><code>mupdf [options] file[page_number]</code></pre><h2>DESCRIPTION</h2>
<p><b>MuPDF</b> is a document viewer that can show <b>PDF,</b> <b>XPS,</b> <b>EPUB,</b> <b>XHTML,</b> <b>CBZ,</b> and various image formats such as <b>PNG,</b> <b>JPEG,</b> <b>GIF,</b> and <b>TIFF.</b></p>
 <h2>OPTIONS</h2>
<p>A description of each of the supported options is included below.</p>

<dl> 
<dt><b>-b box-name</b></dt> 
<dd>Use the given page box (MediaBox, CropBox, BleedBox, TrimBox, or ArtBox)</dd> 
<dt><b>-c profile-filename</b></dt> 
<dd>Set the display ICC profile to the one in the named file.</dd> 
<dt><b>-p password</b></dt> 
<dd>Uses the given password to open an encrypted PDF file. The password is tried both as user and owner password.</dd> 
<dt><b>-r resolution</b></dt> 
<dd>Changes the initial zoom level, specified as the resolution in dpi. The default value is 72.</dd> 
<dt><b>-A bits</b></dt> 
<dd>Changes the anti-aliasing quality, specified as a number of bits between 0 (off) and 8 (best). The default value is 8.</dd> 
<dt><b>-B RRGGBB</b></dt> 
<dd>Sets the full-page black tint using hexadecimal color syntax. The default value is 303030.</dd> 
<dt><b>-C RRGGBB</b></dt> 
<dd>Sets the full-page white tint using hexadecimal color syntax. The default value is FFFFF0.</dd> 
<dt><b>-H height</b></dt> 
<dd>Page height in points for EPUB layout.</dd> 
<dt><b>-I</b></dt> 
<dd>Invert colors.</dd> 
<dt><b>-J</b></dt> 
<dd>Disable JavaScripts in PDF forms.</dd> 
<dt><b>-R extraction-options</b></dt> 
<dd>Enable reflow and set the text extraction options.</dd> 
<dt><b>-S size</b></dt> 
<dd>Font size in points for EPUB layout.</dd> 
<dt><b>-U CSS-file</b></dt> 
<dd>User style sheet for EPUB layout.</dd> 
<dt><b>-W width</b></dt> 
<dd>Page width in points for EPUB layout.</dd> 
<dt><b>-X</b></dt> 
<dd>Disable document styles for EPUB layout.</dd> 
<dt><b>-Y factor</b></dt> 
<dd>Set the UI scaling factor.  </dd>
</dl> <h2>MOUSE BEHAVIOR</h2>
<dl> 
<dt><b>Left mouse button click</b></dt> 
<dd>A left click on a hyper link follows the link. In presentation mode advances to the next page.</dd> 
<dt><b>Right mouse button click</b></dt> 
<dd>In presentation mode goes back to the previous page.</dd> 
<dt><b>Left mouse button drag</b></dt> 
<dd>Pan the page. Panning beyond the bottom or top edge will go to the next or previous page.</dd> 
<dt><b>Right mouse button drag</b></dt> 
<dd>Select text in an area. On X11, the selected text can be pasted in another application with a middle click. Press <b>Ctrl+C</b> to copy the selected text to the clipboard. On Windows, the selected text will automatically be copied to the clipboard.</dd> 
<dt><b>Scroll wheel</b></dt> 
<dd>Pan page up or down. Does not change page when reaching the bottom or top edge.</dd> 
<dt><b>Shift + Scroll wheel</b></dt> 
<dd>Pan page left or right.</dd> 
<dt><b>Control + Scroll wheel</b></dt> 
<dd>Zoom in or out.  </dd>
</dl> <h2>KEY BINDINGS</h2>
<p>Page navigation:</p>
<dl> 
<dt><b>. pgdn space</b></dt> 
<dd>Go to the next page.</dd> 
<dt><b>, pgup b</b></dt> 
<dd>Go to the previous page.</dd> 
<dt><b>123g</b></dt> 
<dd>Go to page 123.</dd> 
<dt><b>g, G</b></dt> 
<dd>Go to the first or last page.</dd> 
<dt><b>m</b></dt> 
<dd>Mark current page for snap back. Up to 256 pages can be marked.</dd> 
<dt><b>t</b></dt> 
<dd>Go backward one step in mark history.</dd> 
<dt><b>T</b></dt> 
<dd>Go forward one step in mark history.</dd> 
<dt><b>[0–9]m</b></dt> 
<dd>Save the current page number in the numbered register.</dd> 
<dt><b>[0–9]t</b></dt> 
<dd>Go to the page saved in the numbered register.  </dd>
</dl>
<p>Zooming and rotating:</p>
<dl> 
<dt><b>+, -</b></dt> 
<dd>Zoom in or out.</dd> 
<dt><b>W, H</b></dt> 
<dd>Zoom page to exactly fit width/height of window.</dd> 
<dt><b>Z</b></dt> 
<dd>Zoom page to fit either to width or height of window.</dd> 
<dt><b>z</b></dt> 
<dd>Reset zoom level.</dd> 
<dt><b>[, ]</b></dt> 
<dd>Rotate page left (counter-clockwise) or right (clockwise).</dd> 
<dt><b>w</b></dt> 
<dd>Shrinkwrap window to fit the page.</dd> 
<dt><b>f</b></dt> 
<dd>Toggles fullscreen mode.  </dd>
</dl>
<p>Panning:</p>
<dl> 
<dt><b>h, left, j, k, l, right</b></dt> 
<dd>Pan page left, down, up, or right.  </dd>
</dl>
<p>Searching:</p>
<dl> 
<dt><b>/, ?</b></dt> 
<dd>Search for text forwards or backwards.</dd> 
<dt><b>n, N</b></dt> 
<dd>Find the next/previous search result.  </dd>
</dl>
<p>Miscellaneous:</p>
<dl> 
<dt><b>F1</b></dt> 
<dd>Show key bindings help.</dd> 
<dt><b>Escape</b></dt> 
<dd>Stop searching and/or remove focus from annotation/widget.</dd> 
<dt><b>&lt;, &gt;</b></dt> 
<dd>Increase/decrease EPUB/XHTML font size.</dd> 
<dt><b>r</b></dt> 
<dd>Reload file.</dd> 
<dt><b>p</b></dt> 
<dd>Toggle presentation mode. (mupdf-x11 only)</dd> 
<dt><b>P</b></dt> 
<dd>Displays the current page number temporarily.</dd> 
<dt><b>c</b></dt> 
<dd>Toggle between color and grayscale rendering. (mupdf-x11 only)</dd> 
<dt><b>C</b></dt> 
<dd>Toggle full-page color tinting.</dd> 
<dt><b>I</b></dt> 
<dd>Toggle between normal and inverted color rendering.</dd> 
<dt><b>E</b></dt> 
<dd>Toggle ICC color mode.</dd> 
<dt><b>e</b></dt> 
<dd>Toggle spot color mode.</dd> 
<dt><b>A</b></dt> 
<dd>Set bit of anti-aliasing to use. The default is 8. 0 means no anti-aliasing, 9 means no anti-aliasing, centre-of-pixel rule, 10 means no anti-aliasing, any-part-of-a-pixel rule.</dd> 
<dt><b>P</b></dt> 
<dd>Show page number and total number of pages.</dd> 
<dt><b>i</b></dt> 
<dd>Show dialog box with informationa about the openend document.</dd> 
<dt><b>B</b></dt> 
<dd>Change used page box. (MediaBox, CropBox, BleedBox, TrimBox, or ArtBox) The active page box is mentioned in the information dialog box.</dd> 
<dt><b>o</b></dt> 
<dd>Show/hide document outline panel.</dd> 
<dt><b>a</b></dt> 
<dd>Show/hide annotation panel.</dd> 
<dt><b>R</b></dt> 
<dd>Show/hide redaction panel.</dd> 
<dt><b>u</b></dt> 
<dd>Show/hide undo/redo panel.</dd> 
<dt><b>Y</b></dt> 
<dd>Show/hide layers list.</dd> 
<dt><b>o</b></dt> 
<dd>Start/stop highlighting links.</dd> 
<dt><b>F</b></dt> 
<dd>Start/stop highlighting form widgets.</dd> 
<dt><b>` F12</b></dt> 
<dd>Show JS console.</dd> 
<dt><b>S</b></dt> 
<dd>Save updated document file.</dd> 
<dt><b>q</b></dt> 
<dd>Quit.  </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Sending a <b>SIGHUP</b> signal to the mupdf process will also cause the viewed file to be reloaded automatically, for use in e.g. build scripts.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>BROWSER</b></dt> 
<dd>When <b>mupdf</b> opens a link it first uses BROWSER to browse the link and falls back to &quot;xdg-open&quot; if BROWSER is not defined.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mutool/">mutool</a></b>(1).</p>
 <h2>AUTHOR</h2>
<p>MuPDF is Copyright 2006–2025 Artifex Software, Inc.</p>
