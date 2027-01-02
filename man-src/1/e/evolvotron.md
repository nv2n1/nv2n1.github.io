---
title: "evolvotron(1)"
name: "evolvotron"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evolvotron/"
description: "evolvotron – Creates generative art by an interactive evolutionary process."
---

<p>evolvotron – Creates generative art by an interactive evolutionary process.</p>
 <h2>SYNOPSIS</h2>
<pre><code>evolvotron [Qt options] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>evolvotron</b> is interactive &quot;generative art&quot; software to evolve images/textures/patterns through an iterative process of random mutation and user-selection driven evolution. Basically it displays a grid of random images; you click on one you like and the rest of the grid is refilled with variants of the one you picked.</p>
<p>This man page describes only the command line options. A more complete manual fully describing usage via the application's GUI is accessible from the application's &quot;Help&quot; menu once it is running.</p>
 <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-a, --autocool</b></dt> 
<dd>Enable autocooling by default.  </dd> 
<dt><b>-F, --fullscreen</b></dt> 
<dd>Start in &quot;fullscreen&quot; mode (window manager permitting). [Press &quot;Esc&quot; key to revert to normal windowed mode].  </dd> 
<dt><b>-g, --grid</b></dt> 
<dd><i>colsxrows</i> Number of columns in image display grid (defaults to 5x6).  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of command-line options and exit.  </dd> 
<dt><b>-j, --jitter</b></dt> 
<dd>Enable sample jittering.  </dd> 
<dt><b>-m, --multisample</b></dt> 
<dd><i>multisample</i> Enables antialiased rendering. Valid values are 1,2,3,4. This specifies the size of the sub-pixel sampling grid, so 1 provides the default one-sample-per-pixel behaviour, while 4 provides 16 samples per pixel on a 4x4 grid.  </dd> 
<dt><b>-M, --menuhide</b></dt> 
<dd>Start with menu and status bars suppressed. [Press &quot;Esc&quot; key to display them].  </dd> 
<dt><b>-p, -spheremap</b></dt> 
<dd>Create spheremaps instead of planar textures. NB The middle-mouse adjustments will not behave as expected in this mode.  </dd> 
<dt><b>-S, --startup</b></dt> 
<dd><i>filename</i> Specify a function file to be loaded on startup. This option can be used multiple times, and any positional arguments will also be interpreted as such. Loaded functions are placed on the grid from left to right, top to bottom; if multiple functions in excess of what is needed to fill the grid cells are provided, the extras will be ignored. If the grid is not fully filled with startup functions, the remaining cells are filled at random normally. Note that resetting the application will reload the specified function files again. Also note that using this option multiple times has the potential to generate a lot of loading error dialogs if e.g the path to all the files is wrong.  </dd> 
<dt><b>-U, --shuffle</b></dt> 
<dd>Use in conjunction with -S / --startup options, randomly shuffles the order the specified startup images are displayed in. A fresh shuffle will be also be used when the application is reset.  </dd>
</dl> <h2>ANIMATION OPTIONS</h2>
<dl> 
<dt><b>-f, --frames</b></dt> 
<dd><i>frames</i> Number of frames to animate (defaults to 1 i.e no animaton)  </dd> 
<dt><b>-l, --linear</b></dt> 
<dd>Vary z linearly with time rather than sinusoidally over animation period.  </dd> 
<dt><b>-s, --fps</b></dt> 
<dd><i>framerate</i> Specify rate at which animations are displayed (as an integer number of frames per second). Defaults to 8.  </dd>
</dl> <h2>POWER-USER / DEBUG OPTIONS</h2>
<dl> 
<dt><b>-D, --debug</b></dt> 
<dd>Debug mode. Currently simply sets function weightings so virtually all function nodes are FunctionNoiseOneChannel. This is really only useful to developers in conjunction with the -F/-u options.  </dd> 
<dt><b>-E, --enlarement-threadpool</b></dt> 
<dd>Use a separate thread pool for computing enlargements. Using this option ensures computation of enlargements continue to make some progress even while the main grid is being actively worked on. However, this will be at the expense of main grid rendering performance. Without this option, enlargements' final high-resolution renderings are invariably lower priority than computation for images in the main grid. See also the -N option to control the priority of threads in this pool.  </dd> 
<dt><b>-n, --nice</b></dt> 
<dd><i>niceness</i> Niceness of compute threads relative to the main application thread (defaults to 4).  </dd> 
<dt><b>-N, --Nice</b></dt> 
<dd><i>niceness</i> Niceness (relative to the main application thread) of compute threads dealing with enlargements (defaults to 8). Only effective in conjunction with a separate enlargement threadool (--E option).  </dd> 
<dt><i>QtOptions</i></dt> 
<dd>The Qt GUI system recognizes an number of additional options (for example, standard X11 things like -geometry &lt;width&gt;x&lt;height&gt;; consult the Qt documentation for more information). Note that these don't use the Gnu &quot;double minus&quot; option style used for evolvotron options.  </dd> 
<dt><b>-t, --threads</b></dt> 
<dd><i>threads</i> Number of compute threads in a thread pool (defaults to number of CPUs)  </dd> 
<dt><b>-u, --unwrapped</b></dt> 
<dd>Use with the -F option to stop the specified function from being wrapped by a random colouring and spatial transform node.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode. Probably most useful for getting a list of supported function names for use with the --F option.  </dd> 
<dt><b>-x, --favourite</b></dt> 
<dd><i>functionname</i> Force a specific function type to be used at the top level of all new image function trees (wrapped by random colour and spatial transforms, unless the --unwrapped option is also specified). This can also be controlled from the &quot;Favourite&quot; dialog.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>evolvotron -F FunctionSpiralLinear</p>
<p>evolvotron -F FunctionKaleidoscope -u</p>
 <h2>AUTHOR</h2>
<p><b>evolvotron</b> was written by Tim Day (www.timday.com) and is released under the conditions of the GNU General Public License. For further details see the application's &quot;About&quot; dialog (accessible from the &quot;Help&quot; menu), or the file LICENSE supplied with the source code.</p>
 <h2>SEE ALSO</h2>
<p>evolvotron_mutate(1), evolvotron_render(1)</p>
