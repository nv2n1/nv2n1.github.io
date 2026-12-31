---

title: "cacaview(1)"
name: "cacaview"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cacaview/"
description: "cacaview – ASCII image browser"
---

<p>cacaview – ASCII image browser</p> <h2>SYNOPSIS</h2>
<pre><code>cacaview [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cacaview</b> is a lightweight text mode image viewer. It renders images using colour ASCII characters. It is a powerful add-on to famous console programs such as the mutt email client, the slrn newsreader and the links or w3m web browsers.</p>
<p><b>cacaview</b> can load the most widespread image formats: PNG, JPEG, GIF, PNG, BMP etc.</p>
<p>You can zoom and scroll the image around for more details, and choose four different dithering modes. All commands are accessible through a single key press.</p> <h2>KEYS</h2>
<dl> 
<dt><b>?</b></dt> 
<dd>show the help screen</dd> 
<dt><b>n, p</b></dt> 
<dd>switch to next image, previous image</dd> 
<dt><b>Left, Right, Up, Down or h, l, k, j</b></dt> 
<dd>scroll the image around</dd> 
<dt><b>+, -</b></dt> 
<dd>zoom in and out</dd> 
<dt><b>z</b></dt> 
<dd>reset the zoom level to normal</dd> 
<dt><b>f</b></dt> 
<dd>switch fullscreen mode (hide/show menu and status bars)</dd> 
<dt><b>d</b></dt> 
<dd>toggle the dithering mode (no dithering, 4x4 ordered dithering, 8x8 ordered dithering and random dithering)</dd> 
<dt><b>q</b></dt> 
<dd>exit the program</dd>
</dl> <h2>EXAMPLE</h2>
<p>cacaview /usr/share/pixmaps/*.*</p> <h2>BUGS</h2>
<p>There is no support for aspect ratio yet. Also, since there is no way yet to load an image from <b>cacaview</b> it is completely useless when run without an argument.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-img2txt/">img2txt</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
