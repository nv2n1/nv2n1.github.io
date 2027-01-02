---
title: "tfman(1)"
name: "tfman"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tfman/"
description: "tfman – Swank manual page browser"
---

<p>tfman – Swank manual page browser</p> <h2>SYNOPSIS</h2>
<pre><code>tfman [-h] [-V] [-q] files</code></pre><h2>DESCRIPTION</h2>
<p><b>tfman</b> displays manual pages ala <b><a href="/docs/linux/man/1-man/">man</a>(1)</b> using the Notcurses (<b>notcurses(3)</b>) terminal UI library.</p> <h2>OPTIONS</h2>
<p><b>-V</b>: Print the program name and version, and exit with success.</p>
<p><b>-h</b>: Print help information, and exit with success.</p>
<p><b>-q</b>: Don't wait for any input, and don't use the alternate screen.</p>
<p>files: Files to render.</p>
<p>If successfully loaded and parsed, the top of the page will be visible. In the lower right corner is a listing of page sections. By default, the page browser is in use; press Tab to move between the page browser and the structure browser. Press 's' to toggle the structure browser's visibility.</p>
<p><b>tfman</b> can identify gzipped manual pages, and inflate them on the fly.</p> <h2>NOTES</h2>
<p>The following keypresses are recognized:</p>
<dl> 
<dt>•</dt> 
<dd><b>Ctrl-L</b>: Redraw the screen.</dd> 
<dt>•</dt> 
<dd><b>q</b>: Quit.</dd> 
<dt>•</dt> 
<dd><b>k</b>/<b>up</b>: Move up by one line.</dd> 
<dt>•</dt> 
<dd><b>b</b>/<b>pgup</b>: Move up by one page.</dd> 
<dt>•</dt> 
<dd><b>h</b>/<b>left</b>: Move up by one section.</dd> 
<dt>•</dt> 
<dd><b>j</b>/<b>down</b>: Move down by one line.</dd> 
<dt>•</dt> 
<dd><b>f</b>/<b>pgdown</b>: Move down by one page.</dd> 
<dt>•</dt> 
<dd><b>l</b>/<b>right</b>: Move down by one section.</dd> 
<dt>•</dt> 
<dd><b>g</b>/<b>home</b>: Go to first line in file.</dd> 
<dt>•</dt> 
<dd><b>s</b>: Toggle the structure browser's visibility.</dd>
</dl>
<p>The mouse wheel can also be used to move up and down within the active browser.</p> <h2>BUGS</h2>
<p><b>tfman</b> does not currently (and is unlikely to ever) support the full <b>groff</b> macro language.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a>(1)</b>, <b>notcurses(3)</b>, <b><a href="/docs/linux/man/7-groff_man/">groff_man</a>(7)</b>, <b><a href="/docs/linux/man/7-man-pages/">man-pages</a>(7)</b>, <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
