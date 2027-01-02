---
title: "kitten-icat(1)"
name: "kitten-icat"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-icat/"
description: "kitten-icat – Display images in the terminal"
---

<p>kitten-icat - Display images in the terminal</p> <h2>Overview</h2>
<p><i>Display images in the terminal</i></p>
<p>The <b>icat</b> kitten can be used to display arbitrary images in the <i>kitty</i> terminal. Using it is as simple as:</p> 
<pre>kitten icat image.jpeg
</pre>
<p>It supports all image types supported by ImageMagick &lt;https://www.imagemagick.org&gt;. It even works over SSH. For details, see the kitty graphics protocol.</p>
<p>You might want to create an alias in your shell's configuration files:</p> 
<pre>alias icat=&quot;kitten icat&quot;
</pre>
<p>Then you can simply use <b>icat image.png</b> to view images.</p>
<p><b>Note:</b></p> <p>ImageMagick &lt;https://www.imagemagick.org&gt; must be installed for the full range of image types. Without it only PNG/JPG/GIF/BMP/TIFF/WEBP are supported.</p><p><b>Note:</b></p> <p>kitty's image display protocol may not work when used within a terminal multiplexer such as <b>screen</b> or <b>tmux</b>, depending on whether the multiplexer has added support for it or not.</p><p>The <b>icat</b> kitten has various command line arguments to allow it to be used from inside other programs to display images. In particular, <b>--place</b>, <b>--detect-support</b> and <b>--print-window-size</b>.</p>
<p>If you are trying to integrate icat into a complex program like a file manager or editor, there are a few things to keep in mind. icat normally works by communicating over the TTY device, it both writes to and reads from the TTY. So it is imperative that while it is running the host program does not do any TTY I/O. Any key presses or other input from the user on the TTY device will be discarded. If you would instead like to use it just as a backend to generate the escape codes for image display, you need to pass it options to tell it the window dimensions, where to place the image in the window and the transfer mode to use. If you do that, it will not try to communicate with the TTY device at all. The requisite options are: <b>--use-window-size</b>, <b>--place</b> and <b>--transfer-mode</b>, <b>--stdin=no</b>. For example, to demonstrate usage without access to the TTY:</p> 
<pre>zsh -c 'setsid kitten icat --stdin=no --use-window-size $COLUMNS,$LINES,3000,2000 --transfer-mode=file myimage.png'
</pre>
<p>Here, <b>setsid</b> ensures icat has no access to the TTY device. The values, 3000, 2000 are made up. They are the window width and height in pixels, to obtain which access to the TTY is needed.</p>
<p>To be really robust you should consider writing proper support for the kitty graphics protocol in the program instead. Nowadays there are many libraries that have support for it.</p> <h2>Source code for icat</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/icat&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten icat [options] image-file-or-url-or-directory ...
</pre>
<p>A cat like utility to display images in the terminal. You can specify multiple image files and/or directories. Directories are scanned recursively for image files. If STDIN is not a terminal, image data will be read from it as well. You can also specify HTTP(S) or FTP URLs which will be automatically downloaded and displayed.</p> <h3>Options</h3> <dl> 
<dt><b>--align &lt;ALIGN&gt;</b></dt> 
<dd>Horizontal alignment for the displayed image. Default: <b>center</b> Choices: <b>center</b>, <b>left</b>, <b>right</b></dd>
</dl><dl> 
<dt><b>--place &lt;PLACE&gt;</b></dt> 
<dd>Choose where on the screen to display the image. The image will be scaled to fit into the specified rectangle. The syntax for specifying rectangles is &lt;width&gt;x&lt;height&gt;@&lt;left&gt;x&lt;top&gt;. All measurements are in cells (i.e. cursor positions) with the origin (0, 0) at the top-left corner of the screen. Note that the <b>--align</b> option will horizontally align the image within this rectangle. By default, the image is horizontally centered within the rectangle. Using place will cause the cursor to be positioned at the top left corner of the image, instead of on the line after the image.</dd>
</dl><dl> 
<dt><b>--scale-up [=no]</b></dt> 
<dd>Cause images that are smaller than the specified area to be scaled up to use as much of the specified area as possible. The specified area depends on either the <b>--place</b> or the <b>--fit</b> options.</dd>
</dl><dl> 
<dt><b>--fit &lt;FIT&gt;</b></dt> 
<dd>When not using <b>--place</b>, control how the image is scaled relative to the screen. You can have it fit in the screen width or height or both or neither. Default: <b>width</b> Choices: <b>both</b>, <b>height</b>, <b>none</b>, <b>width</b></dd>
</dl><dl> 
<dt><b>--background &lt;BACKGROUND&gt;</b></dt> 
<dd>Specify a background color, this will cause transparent images to be composited on top of the specified color. Default: <b>none</b></dd>
</dl><dl> 
<dt><b>--mirror &lt;MIRROR&gt;</b></dt> 
<dd>Mirror the image about a horizontal or vertical axis or both. Default: <b>none</b> Choices: <b>both</b>, <b>horizontal</b>, <b>none</b>, <b>vertical</b></dd>
</dl><dl> 
<dt><b>--clear [=no]</b></dt> 
<dd>Remove all images currently displayed on the screen. Note that this cannot work with terminal multiplexers such as tmux since only the multiplexer can know the position of the screen.</dd>
</dl><dl> 
<dt><b>--clear-all [=no]</b></dt> 
<dd>Remove all images from screen and scrollback. Note that with terminal multiplexers like tmux, this will move images from all panes.</dd>
</dl><dl> 
<dt><b>--transfer-mode &lt;TRANSFER_MODE&gt;</b></dt> 
<dd>Which mechanism to use to transfer images to the terminal. The default is to auto-detect. file means to use a temporary file, memory means to use shared memory, stream means to send the data via terminal escape codes. Note that if you use the file or memory transfer modes and you are connecting over a remote session then image display will not work. Default: <b>detect</b> Choices: <b>detect</b>, <b>file</b>, <b>memory</b>, <b>stream</b></dd>
</dl><dl> 
<dt><b>--detect-support [=no]</b></dt> 
<dd>Detect support for image display in the terminal. If not supported, will exit with exit code 1, otherwise will exit with code 0 and print the supported transfer mode to stderr, which can be used with the <b>--transfer-mode</b> option.</dd>
</dl><dl> 
<dt><b>--detection-timeout &lt;DETECTION_TIMEOUT&gt;</b></dt> 
<dd>The amount of time (in seconds) to wait for a response from the terminal, when detecting image display support. Default: <b>10</b></dd>
</dl><dl> 
<dt><b>--use-window-size &lt;USE_WINDOW_SIZE&gt;</b></dt> 
<dd>Instead of querying the terminal for the window size, use the specified size, which must be of the format: width_in_cells,height_in_cells,width_in_pixels,height_in_pixels</dd>
</dl><dl> 
<dt><b>--print-window-size [=no]</b></dt> 
<dd>Print out the window size as &lt;width&gt;x&lt;height&gt; (in pixels) and quit. This is a convenience method to query the window size if using <b>kitten icat</b> from a scripting language that cannot make termios calls.</dd>
</dl><dl> 
<dt><b>--stdin &lt;STDIN&gt;</b></dt> 
<dd>Read image data from STDIN. The default is to do it automatically, when STDIN is not a terminal, but you can turn it off or on explicitly, if needed. Default: <b>detect</b> Choices: <b>detect</b>, <b>no</b>, <b>yes</b></dd>
</dl><dl> 
<dt><b>--silent [=no]</b></dt> 
<dd>Not used, present for legacy compatibility.</dd>
</dl><dl> 
<dt><b>--engine &lt;ENGINE&gt;</b></dt> 
<dd>The engine used for decoding and processing of images. The default is to use the most appropriate engine. The <b>builtin</b> engine uses Go's native imaging libraries. The <b>magick</b> engine uses ImageMagick which requires it to be installed on the system. Default: <b>auto</b> Choices: <b>auto</b>, <b>builtin</b>, <b>magick</b></dd>
</dl><dl> 
<dt><b>--z-index &lt;Z_INDEX&gt;, -z &lt;Z_INDEX&gt;</b></dt> 
<dd>Z-index of the image. When negative, text will be displayed on top of the image. Use a double minus for values under the threshold for drawing images under cell background colors. For example, <b>--1</b> evaluates as -1,073,741,825. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--loop &lt;LOOP&gt;, -l &lt;LOOP&gt;</b></dt> 
<dd>Number of times to loop animations. Negative values loop forever. Zero means only the first frame of the animation is displayed. Otherwise, the animation is looped the specified number of times. Default: <b>-1</b></dd>
</dl><dl> 
<dt><b>--hold [=no]</b></dt> 
<dd>Wait for a key press before exiting after displaying the images.</dd>
</dl><dl> 
<dt><b>--unicode-placeholder [=no]</b></dt> 
<dd>Use the Unicode placeholder method to display the images. Useful to display images from within full screen terminal programs that do not understand the kitty graphics protocol such as multiplexers or editors. See Unicode placeholders for details. Note that when using this method, images placed (with <b>--place</b>) that do not fit on the screen, will get wrapped at the screen edge instead of getting truncated. This wrapping is per line and therefore the image will look like it is interleaved with blank lines.</dd>
</dl><dl> 
<dt><b>--passthrough &lt;PASSTHROUGH&gt;</b></dt> 
<dd>Whether to surround graphics commands with escape sequences that allow them to passthrough programs like tmux. The default is to detect when running inside tmux and automatically use the tmux passthrough escape codes. Note that when this option is enabled it implies <b>--unicode-placeholder</b> as well. Default: <b>detect</b> Choices: <b>detect</b>, <b>none</b>, <b>tmux</b></dd>
</dl><dl> 
<dt><b>--image-id &lt;IMAGE_ID&gt;</b></dt> 
<dd>The graphics protocol id to use for the created image. Normally, a random id is created if needed. This option allows control of the id. When multiple images are sent, sequential ids starting from the specified id are used. Valid ids are from 1 to 4294967295. Numbers outside this range are automatically wrapped. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--no-trailing-newline [=no], -n [=no]</b></dt> 
<dd>By default, the cursor is moved to the next line after displaying an image. This option, prevents that. Should not be used when catting multiple images. Also has no effect when the <b>--place</b> option is used.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
