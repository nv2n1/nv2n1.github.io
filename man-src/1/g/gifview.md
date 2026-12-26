---

title: "gifview(1)"
name: "gifview"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifview/"
description: "gifview – displays GIF images and animations on the X window system"
---

<p>gifview – displays GIF images and animations on the X window system</p> <h2>SYNOPSIS</h2>
<pre><code>gifview [--display display] [options]
    [filenames and frames]...</code></pre><h2>DESCRIPTION</h2>
<p><b>gifview</b> displays GIF image files on workstations and terminals running the X Window System. <b>gifview</b> understands multi-image GIFs, which can be displayed either as slideshows or as animations.</p> <h2>INTERACTION</h2>
<p><b>gifview</b> windows recognize several keystrokes and button commands. Many of them are only useful for multi-image GIFs.</p>
<dl> 
<dt>Space or <b>n</b></dt> 
<dd>Go to the next frame.</dd> 
<dt><b>b</b> or <b>p</b></dt> 
<dd>Go to the previous frame.</dd> 
<dt><b>r</b> or <b>&lt;</b></dt> 
<dd>Go to the first frame.</dd> 
<dt><b>&gt;</b></dt> 
<dd>Go to the last frame.</dd> 
<dt>ESC</dt> 
<dd>Stop the animation.</dd> 
<dt><b>s</b> or <b>a</b></dt> 
<dd>Toggle between animation and slideshow mode.</dd> 
<dt><b>u</b></dt> 
<dd>Toggle between normal and unoptimized mode.</dd> 
<dt>Backspace</dt> 
<dd>Delete this window.</dd> 
<dt><b>q</b></dt> 
<dd>Quit <b>gifview</b>.</dd>
</dl>
<p>Left-clicking on a window goes to the next frame; right-clicking on a window deletes that window.</p> <h2>COMMAND LINE</h2>
<p><b>gifview</b>'s command line consists of <i>GIF input files</i> and <i>options</i>. Most options start with a dash (-) or plus (+); frame selections, a kind of option, start with a number sign (#). Anything else is a GIF input file.</p>
<p><b>gifview</b> displays one window for each GIF input file you specify. If no GIF input file is given, or you give the special filename `-', it reads from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--animate</b>, <b>-a</b><b></b></dt> 
<dd>Animate multi-image GIFs by default. Normally, multi-image GIFs first appear in slideshow mode. You can always use the `<b>a</b>' keystroke to toggle between modes. This option has a converse, `<b>--no-animate</b>' or `<b>+a</b>'.  </dd> 
<dt><b>--unoptimize</b>, <b>-U</b><b></b></dt> 
<dd>Display multi-image GIFs as ``unoptimized'', which shows a faithful representation of what a user will see at each frame of an animation. See <b><a href="/docs/linux/man/1-gifsicle/">gifsicle</a></b>(1) for a more detailed description of unoptimization. This option has a converse, `<b>--no-unoptimize</b>' or `<b>+U</b>'. GIFs are always displayed unoptimized in animation mode.  </dd> 
<dt><i><b>-d </b><i>display</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--display </b><i>display</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Sets the X display to <i>display</i>. This option must come before any GIF files.  </dd> 
<dt><i><b>--name </b><i>name</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Sets the application name under which resources are found, rather than the default of &quot;gifview&quot;. Since <b>gifview</b> itself does not use the resource database, this is mostly useful for communication with your window manager.  </dd> 
<dt><i><b>--geometry </b><i>geometry</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the size and position of <b>gifview</b>'s windows. This is a standard X option. At most one <b>--geometry</b><b></b><b></b> option can be given per window (that is, per input GIF file).  </dd> 
<dt><i><b>--title </b><i>title</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Sets the <b>gifview</b> window's title. The default is &quot;gifview&quot;, followed by information about the currently displayed file and frame.  </dd> 
<dt><i><b>-w </b><i>window</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--window </b><i>window</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Display the next GIF input in an existing X window, instead of making a new top-level window. This way, you can use <b>gifview</b> to display animated GIFs in a window you created with another program. The <i>window</i> argument should be an integer (<b>gifview</b> will use that window ID) or `root' (<b>gifview</b> will use the root window).  </dd> 
<dt><i><b>--new-window </b><i>window</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Display the next GIF input in a new child of an existing X window. This child window will disappear when <b>gifview</b> exits. The <i>window</i> argument should be an integer (<b>gifview</b> will use that window ID) or `root' (<b>gifview</b> will use the root window).  </dd> 
<dt><b>--install-colormap</b>, <b>-i</b><b></b></dt> 
<dd>Use a private colormap for each window (if you are using a PseudoColor display). This avoids polluting the existing colormap, and may produce better results if your colormap is full, but causes annoying colormap flashing.  </dd> 
<dt><i><b>--background </b><i>color</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--bg </b><i>color</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the background color, which is used for transparent pixels.  </dd> 
<dt><i><b>--min-delay </b><i>delay</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the minimum delay between frames to <i>delay</i>, which is measured in hundredths of a second. Default is 0.  </dd> 
<dt><i><b>--fallback-delay </b><i>delay</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the frame delay of GIFs that do not specify a delay value or have a delay of 0. The final value is still subject to the value of --min-delay. Like --min-delay, <i>delay</i> is measured in hundredths of a second. Default is 0.  </dd> 
<dt><b>--no-interactive</b>, <b>+e</b><b></b></dt> 
<dd>Don't pay attention to mouse buttons or keystrokes.  </dd> 
<dt><b>--memory-limit</b>lim<b></b><b></b></dt> 
<dd>Cache at most <i>lim</i> megabytes of images in memory when animating. Default is 40.  </dd> 
<dt><b>--help</b><b></b><b></b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>--version</b><b></b><b></b></dt> 
<dd>Print the version number and some quickie warranty information and exit.</dd>
</dl> <h3>Frame Selections</h3>
<p>A frame selection tells <b>gifview</b> which frame to initially display from the current input file. They are useful only for animations, as non-animated GIFs only have one frame. Frame selections can only be displayed in slideshow mode.</p>

<dl> 
<dt><b>#</b><i>num</i></dt> 
<dd>Select frame <i>num</i>. (The first frame is `<b>#0</b>'. Negative numbers count backwards from the last frame, which is `<b>#-1</b>'.)</dd> 
<dt><b>#</b><i>name</i></dt> 
<dd>Select the frame named <i>name</i>.</dd>
</dl>
<p>If you give two or more frame selections, you will get one window per frame selection.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gifsicle/">gifsicle</a></b>(1)</p> <h2>BUGS</h2>
<p>Please email suggestions, additions, patches and bugs to ekohler@gmail.com.</p> <h2>AUTHORS</h2>
<p>Eddie Kohler, ekohler@gmail.com <br/> http://www.read.seas.harvard.edu/~kohler/</p>
<p>http://www.lcdf.org/gifsicle/ <br/> The <b>gifsicle</b> home page.</p>
