---
title: "imv-wayland(1)"
name: "imv-wayland"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imv-wayland/"
description: "imv – Image viewer for X11 and Wayland"
---

<p>imv – Image viewer for X11 and Wayland</p> <h2>DESCRIPTION</h2>
<p>imv is an image viewer for X11 and Wayland, aimed at users of tiling window managers. It supports a wide variety of image file formats, including animated gif files. imv will automatically reload the current image, if it is changed on disk.</p> <h2>SYNOPSIS</h2>
<pre><code>imv [options] [paths...]</code></pre><h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Show help message and quit.</p>
<p><b>-v</b></p>
<p>Show version and quit.</p>
<p><b>-b</b> &lt;background&gt;</p>
<p>Set the background colour. Can either be a 6-digit hexadecimal colour code or <i>checks</i> to show a chequered background.</p>
<p><b>-c</b> &lt;command&gt;</p>
<p>Specify a command to be run on launch, after the configuration has been loaded. Can be used to configure custom keys with the bind command. This option can be used multiple times. Commands are run in the order that they have been passed to imv.</p>
<p><b>-d</b></p>
<p>Start with overlay visible.</p>
<p><b>-f</b></p>
<p>Start fullscreen.</p>
<p><b>-i</b> &lt;id&gt;</p>
<p>Set the X11 resource name/wayland app id of the created window.</p>
<p><b>-l</b></p>
<p>List open files to stdout at exit.</p>
<p><b>-n</b> &lt;path|index&gt;</p>
<p>Start with the given path, or index selected.</p>
<p><b>-r</b></p>
<p>Load directories recursively.</p>
<p><b>-s</b> &lt;none|shrink|full|crop&gt;</p>
<p>Set scaling mode to use. <i>none</i> will show each image at its actual size. <i>shrink</i> will scale down the image to fit inside the window. <i>full</i> will both scale up and scale down the image to fit perfectly inside the window. <i>crop</i> will scale and crop the image to fill the window. Defaults to <i>full</i>.</p>
<p><b>-t</b> &lt;slideshow_duration&gt;</p>
<p>Start in slideshow mode, with each image shown for the given number of seconds.</p>
<p><b>-u</b> &lt;linear|nearest_neighbour&gt;</p>
<p>Set upscaling method used by imv.</p>
<p><b>-w</b> &lt;windowtitle&gt;</p>
<p>Set window title when starting imv.</p>
<p><b>-x</b></p>
<p>Disable looping of input paths.</p>
<p><b>-W</b> &lt;width&gt;</p>
<p>Initial width of window.</p>
<p><b>-H</b> &lt;height&gt;</p>
<p>Initial height of window.</p> <h2>COMMANDS</h2>
<p>Commands can be entered by pressing <b>:</b>. imv supports the following commands:</p>
<p><b>quit</b></p>
<p>Quit imv. Aliased to <i>q</i>.</p>
<p><b>pan</b> &lt;x&gt; &lt;y&gt;</p>
<p>Pan the view by the given amounts.</p>
<p><b>next</b> &lt;offset&gt;</p>
<p>Move forwards by a given number of images. Aliased to <i>n</i></p>
<p><b>prev</b> &lt;offset&gt;</p>
<p>Move backwards by a given number of images. Aliased to <i>p</i></p>
<p><b>goto</b> &lt;index&gt;</p>
<p>Select an image by index. <i>1</i> is the first image, <i>2</i> the second, etc. The last image can be indexed as <i>-1</i>, the second last as <i>-2</i>. Aliased to <i>g</i>.</p>
<p><b>zoom</b> &lt;amount|<i>actual</i>&gt;</p>
<p>Zoom into the image by the given amount. Negative values zoom out. <i>actual</i> resets the zoom to 100%, showing the image at its actual size. Aliased to <i>z</i>.</p>
<p><b>rotate</b> &lt;'to'|<i>by</i>&gt; &lt;angle&gt;</p>
<p>Rotate image clockwise by/to the given amount in degrees.</p>
<p><b>flip</b> &lt;'horizontal'|<i>vertical</i>&gt;</p>
<p>Flip image horizontally/vertically (across vertical/horizontal axis).</p>
<p><b>open</b> [-r] &lt;paths ...&gt;</p>
<p>Add the given paths to the list of open images. If the <i>-r</i> option is specified, do so recursively. Shell expansions may be used. Aliased to <i>o</i>.</p>
<p><b>close</b> [index|<i>all</i>]</p>
<p>Close the currently selected image, or the image at the given index, or all images.</p>
<p><b>fullscreen</b></p>
<p>Toggle fullscreen.</p>
<p><b>overlay</b></p>
<p>Toggle the overlay.</p>
<p><b>exec</b> &lt;command&gt;</p>
<p>Execute a shell command. imv provides various environment variables to the command executed. These are documented in the <i>Environment Variables</i> section.</p>
<p><b>center</b></p>
<p>Recenter the selected image.</p>
<p><b>reset</b></p>
<p>Reset the view, centering the image and using the current scaling mode to rescale it.</p>
<p><b>next_frame</b></p>
<p>If an animated gif is currently being displayed, load the next frame.</p>
<p><b>toggle_playing</b></p>
<p>Toggle playback of the current image if it is an animated gif.</p>
<p><b>scaling</b> &lt;none|shrink|full|crop|next&gt;</p>
<p>Set the current scaling mode. Setting the mode to <i>next</i> advances it to the next mode in the list.</p>
<p><b>upscaling</b> &lt;linear|nearest_neighbour|next&gt;</p>
<p>Set the current upscaling method. Setting the method to <i>next</i> advances it to the next method in the list.</p>
<p><b>slideshow</b> &lt;+amount|-amount|duration&gt;</p>
<p>Increase or decrease the slideshow duration by the given amount in seconds, or set its duration directly. Aliased to <i>ss</i>.</p>
<p><b>background</b> &lt;checks|hexadecimal-code&gt;</p>
<p>Set the background color. <i>checks</i> for a chequerboard pattern, or specify a 6-digit hexadecimal color code. Aliased to <i>bg</i>.</p>
<p><b>bind</b> &lt;keys&gt; &lt;commands&gt;</p>
<p>Binds an action to a set of key inputs. Uses the same syntax as the config file, but without an equals sign between the keys and the commands. For more information on syntax, see <b>imv</b>(5).</p> <h2>DEFAULT BINDS</h2>
<p>imv comes with several binds configured by default</p>
<p><b>q</b></p>
<p>Quit</p>
<p><b>Left arrow,</b></p>
<p>Previous image</p>
<p><b>Right arrow</b></p>
<p>Next Image</p>
<p><b>gg</b></p>
<p>Go to first image</p>
<p><b>G</b></p>
<p>Go to last image</p>
<p><b>j</b></p>
<p>Pan down</p>
<p><b>k</b></p>
<p>Pan up</p>
<p><b>h</b></p>
<p>Pan left</p>
<p><b>l</b></p>
<p>Pan right</p>
<p><b>x</b></p>
<p>Close current image</p>
<p><b>f</b></p>
<p>Toggle fullscreen</p>
<p><b>d</b></p>
<p>Toggle overlay</p>
<p><b>p</b></p>
<p>Print current image to stdout</p>
<p><b>Up arrow</b></p>
<p>Zoom in</p>
<p><b>Down arrow</b></p>
<p>Zoom out</p>
<p><b>i</b></p>
<p>Zoom in</p>
<p><b>o</b></p>
<p>Zoom out</p>
<p><b>+</b></p>
<p>Zoom in</p>
<p><b>-</b></p>
<p>Zoom out</p>
<p><b>Ctrl+r</b></p>
<p>Rotate clockwise by 90 degrees</p>
<p><b>c</b></p>
<p>Center image</p>
<p><b>s</b></p>
<p>Next scaling mode</p>
<p><b>S</b></p>
<p>Next upscaling mode</p>
<p><b>a</b></p>
<p>Zoom to actual size</p>
<p><b>r</b></p>
<p>Reset zoom and pan</p>
<p><b>.</b></p>
<p>Next frame (for animations)</p>
<p><b>Space</b></p>
<p>Pause/play animations</p>
<p><b>t</b></p>
<p>Start slideshow/increase delay by 1 second</p>
<p><b>T</b></p>
<p>Stop slideshow/decrease delay by 1 second</p> <h2>CONFIGURATION</h2>
<p>The path to a config file can be given via the <b>$imv_config</b> environment variable. If not found, imv will search for it in the following locations:</p>

<p>•$XDG_CONFIG_HOME/imv/config (recommended)</p>

<p>•$HOME/.config/imv/config</p>

<p>•$HOME/.imv_config</p>

<p>•$HOME/.imv/config</p>

<p>•/usr/local/etc/imv_config</p>

<p>•/etc/imv_config</p>
<p>A default config file is shipped with imv into /etc/imv_config</p>
<p>For documentation on the config file format, see <b>imv</b>(5).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>When imv executes a shell command, it provides a number of environment variables, exposing imv’s state. These environment variables are also available when customising the window’s title, or the overlay text.</p>
<p><b>$imv_pid</b></p>
<p>The pid of this instance of imv. Useful for running imv-msg in scripts.</p>
<p><b>$imv_current_file</b></p>
<p>Path of currently selected image.</p>
<p><b>$imv_scaling_mode</b></p>
<p>Name of the current scaling mode.</p>
<p><b>$imv_loading</b></p>
<p>1 if a new image is loading, 0 otherwise.</p>
<p><b>$imv_current_index</b></p>
<p>Index of current image, from 1-N.</p>
<p><b>$imv_file_count</b></p>
<p>Total number of files.</p>
<p><b>$imv_width</b></p>
<p>Width of the current image.</p>
<p><b>$imv_height</b></p>
<p>Height of the current image.</p>
<p><b>$imv_scale</b></p>
<p>Scaling of current image in percent.</p>
<p><b>$imv_slideshow_duration</b></p>
<p>Number of seconds each image is shown for.</p>
<p><b>$imv_slideshow_elapsed</b></p>
<p>How long the current image has been shown for.</p> <h2>IPC</h2>
<p>imv can accept commands from another process over a unix socket. Each instance of imv will open a unix socket named <i>$XDG_RUNTIME_DIR/imv-$PID.sock</i>. If $XDG_RUNTIME_DIR is undefined, the socket is placed into <i>/tmp/</i> instead.</p>
<p>The <b>imv-msg</b>(1) utility is provided to simplify this from shell scripts.</p> <h2>AUTHORS</h2>
<p>imv is written and maintained by Harry Jeffery &lt;me@harry.pm&gt; with contributions from other developers.</p>
<p>Full source code and other information can be found at https://sr.ht/~exec64/imv.</p> <h2>SEE ALSO</h2>
<p><b>imv</b>(5) <b>imv-msg</b>(1) <b>imv-dir</b>(1)</p>
