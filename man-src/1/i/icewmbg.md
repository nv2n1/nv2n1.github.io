---
title: "icewmbg(1)"
name: "icewmbg"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icewmbg/"
description: "icewmbg [OPTIONS] [ARGUMENTS]"
---

<h3>NAME</h3>
<pre> icewmbg - a desktop background image manager for IceWM
</pre> <h3>SYNOPSIS</h3>
<p><b>icewmbg</b> [<i>OPTIONS</i>] [<i>ARGUMENTS</i>]</p> <h3>DESCRIPTION</h3>
<p><b>icewmbg</b> can assign a colour or image to the <i>X11</i> desktop background. Common image formats are supported. Each <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) workspace can have its own background.</p>
<p>When the background image changes, <b>icewmbg</b> can be notified to update the background. When switching workspaces, it checks the image file modification time. If it has changed, it reloads the image.</p>
<p><b>icewmbg</b> supports semitransparency. Semitransparent background images and colours can be configured.</p>
<p>It uses RandR or Xinerama to support backgrounds on all connected monitors. When monitors appear/disappear, or change their resolution, <b>icewmbg</b> will adjust. It supports an option for one large background over all monitors.</p>
<p>It will update the &quot;_ICEWMBG_IMAGE&quot; property of the root window to the path of the background image whenever it changes the desktop background.</p>
<p><b>icewmbg</b> is started automatically by <b>icewm-session</b>(1). If there is just a single background for all workspaces, icewmbg may conclude that it can safely exit after setting the desktop background, to free its system memory. If the screen size changes, icewm will then attempt to restart icewmbg, preferably via icewm-session.</p> <h3>ARGUMENTS</h3> <h3>SPECIFIC OPTIONS</h3>
<p>Where multiple values can be given for images or colours, they are separated by comma's. Each such value may be enclosed in double quotes. If <i>FILE</i> is a directory, all images from that directory are used in sorted order. If the value starts with an exclamation mark, as in <i>!FILE</i>, the images from the directory <i>FILE</i> are permuted randomly. Image file names or directory names may have <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) wildcards, or they may start with a tilde or environment variable.</p>
<dl> 
<dt><b>-f</b>, <b>--fork</b></dt> 
<dd>Fork into the background and detach from the terminal.</dd> 
<dt><b>-p</b>, <b>--replace</b></dt> 
<dd>Replace an existing <b>icewmbg</b>. If there is a running <b>icewmbg</b>, it is instructed to quit. The new <b>icewmbg</b> will take over.</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>Tell the running <b>icewmbg</b> to quit. This option is used by <b>icewm-session</b>(1) when <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) exits.</dd> 
<dt><b>-r</b>, <b>--restart</b></dt> 
<dd>Tell the running <b>icewmbg</b> to restart itself. This is useful when settings in have changed. If no icewmbg is active, it starts one.</dd> 
<dt><b>-u</b>, <b>--shuffle</b></dt> 
<dd>Shuffle the list of background images randomly. This option may be given again whenever the running <b>icewmbg</b> should reshuffle its list of background images.</dd> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Load preferences from <i>FILE</i>.</dd> 
<dt><b>-t</b>, <b>--theme</b>=<i>THEME</i></dt> 
<dd>Use the theme named <i>THEME</i>.</dd> 
<dt><b>-i</b>, <b>--image</b>=<i>FILE</i>[,<i>FILE</i>]*</dt> 
<dd>Load background images from each <i>FILE</i>. This overrules the &quot;DesktopBackgroundImage&quot; preference. When more than one image is given, they are assigned to each workspace in the given order.</dd> 
<dt><b>-k</b>, <b>--color</b>=<i>COLOR</i>[,<i>COLOR</i>]*</dt> 
<dd>Use background colours from each <i>COLOR</i>. This overrules the &quot;DesktopBackgroundColor&quot; preference.</dd> 
<dt><b>-s</b>, <b>--semis</b>=<i>FILE</i>[,<i>FILE</i>]*</dt> 
<dd>Load transparency images from each <i>FILE</i>. This overrules the &quot;DesktopTransparencyImage&quot; preference.</dd> 
<dt><b>-x</b>, <b>--trans</b>=<i>NAME</i>[,<i>NAME</i>]</dt> 
<dd>Use transparency colours for each <i>NAME</i>. This overrules the &quot;DesktopTransparencyColor&quot; preference.</dd> 
<dt><b>-e</b>, <b>--center</b>={<i>0</i>|<i>1</i>}</dt> 
<dd>Disable/Enable centring background. This overrules the &quot;DesktopBackgroundCenter&quot; preference.</dd> 
<dt><b>-a</b>, <b>--scaled</b>={<i>0</i>|<i>1</i>}</dt> 
<dd>Disable/Enable scaling background. This overrules the &quot;DesktopBackgroundScaled&quot; preference.</dd> 
<dt><b>-m</b>, <b>--multi</b>={<i>0</i>|<i>1</i>}</dt> 
<dd>Disable or enable a single background over all monitors. This overrules the &quot;DesktopBackgroundMultihead&quot; preference.</dd> 
<dt><b>-y</b>, <b>--cycle</b>=<i>SECONDS</i></dt> 
<dd>Cycle over the list of background images every <i>SECONDS</i>. This overrules the &quot;CycleBackgroundsPeriod&quot; preference.</dd> 
<dt><b>-o</b>, <b>--output=FILE</b></dt> 
<dd>Redirect all output to <i>FILE</i>. A leading tilde or environment variable is expanded.</dd> 
<dt><b>--postpreferences</b></dt> 
<dd>Print a list of all preference values that <b>icewmbg</b> will use.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print a log of actions and some events.</dd>
</dl> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-d</b>, <b>--display</b>=<i>DISPLAY</i></dt> 
<dd>Use <i>DISPLAY</i> to connect to the X server. Otherwise use DISPLAY from the environment.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief usage statement to <i>stdout</i> and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version to <i>stdout</i> and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions to <i>stdout</i> for the program and exit.</dd> 
<dt><b>--sync</b></dt> 
<dd>Use a slow synchronous mode to communicate with the <i>X11</i> server.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Report on some of the activities.</dd>
</dl> <h3>FILES</h3>
<p>Additional arguments, which either are a path or which have an image extension, are assumed to be background image files or directories.</p> <h3>PREFERENCES</h3>
<p>By default <b>icewmbg</b> loads settings from the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) preferences file. See <b>icewm-preferences</b>(5) for details. The settings read are:</p>

<pre>  DesktopBackgroundCenter    - Display desktop background centered
  DesktopBackgroundScaled    - Display desktop background scaled
  DesktopBackgroundColor     - Desktop background color(s)
  DesktopBackgroundImage     - Desktop background image(s)
  ShuffleBackgroundImages    - Shuffle the list of background images
  SupportSemitransparency    - Support for semitransparent terminals
  DesktopTransparencyColor   - Semitransparency background color(s)
  DesktopTransparencyImage   - Semitransparency background image(s)
  DesktopBackgroundMultihead - One background over all monitors
  CycleBackgroundsPeriod     - Seconds between cycling over backgrounds
</pre>
<p>If these settings are set in the <i>preferences</i> file, they can be overridden by the theme in the theme defaults file. To enforce a certain setting, set it in the <i>prefoverride</i> file instead. See <b>icewm-prefoverride</b>(5).</p> <h3>WORKSPACES</h3>
<p>Each workspace can have a unique image. Specify multiple images to <b>DesktopBackgroundImage</b> separated by comma's. Or give at least one directory with images. The images are assigned to each workspace in the order given. When icewm changes workspace, the running icewmbg will adapt the desktop background to the assigned image.</p>
<p>If you specify more images then there are workspaces, then <b>CycleBackgroundsPeriod</b> can set a period. When the period expires, icewmbg will switch to the next set of images. If you give less images than there are workspaces, then icewmbg will reuse previous images for the remaining workspaces.</p> <h3>IMAGE SCALING</h3>
<p>Often a background image has a different width or height than the screen. The image can then be replicated (tiled), centered or scaled. This is controlled by &quot;DesktopBackgroundCenter&quot; and &quot;DesktopBackgroundScaled&quot;. What happens for their combination is given by the following table:</p>

<pre>  center:0 scaled:0 = The background is replicated in both directions.
  center:1 scaled:0 = The background is centered, but not scaled.
  center:1 scaled:1 = Fill one dimension and preserve the aspect ratio.
  center:0 scaled:1 = Fill both dimensions and preserve the aspect ratio.
</pre> <h3>EXAMPLES</h3>
<pre>    # For four unique desktop backgrounds for four workspaces do:
    icewmbg -f -p -i image0,image1,image2,image3
    # Or create a directory with the four images and do:
    icewmbg -f -p -i /path/to/directory
    # The images should have proper image filename extensions.
</pre> <h3>SIGNALS</h3>
<p><b>icewmbg</b> supports the following signals:</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd><b>icewmbg</b> will restart itself.</dd> 
<dt><b>SIGINT</b>, <b>SIGTERM</b></dt> 
<dd><b>icewmbg</b> will terminate.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd><b>icewmbg</b> will reshuffle the list of background images and update the backgrounds of all workspaces.</dd>
</dl> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-preferences</b>(5), <b>icewm-prefoverride</b>(5), <b>wmsetbg</b>(1), <b>xsetbg</b>(1), <b>xwallpaper</b>(1).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
