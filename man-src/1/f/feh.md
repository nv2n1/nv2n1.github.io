---

title: "feh(1)"
name: "feh"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feh/"
description: "feh – image viewer and cataloguer"
---

<p><code>feh</code> – image viewer and cataloguer</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>feh</code></td> <td>[<var>options</var>] [<code>--</code>] [<var>files</var> | <var>directories</var> | <var>URLs ...</var>]</td> </tr>
</table><h2>VERSION</h2>
<p>This manual documents <code>feh</code> 3.12.2</p>
<p>Compile-time switches in this build:</p>
<ul> <li>libcurl remote file support enabled</li> <li>Xinerama multi-monitor support enabled</li> <li>libexif builtin EXIF reader available</li> <li>inotify-based auto-reload of changed files enabled</li> <li>libmagic disabled</li>
</ul> <h2>DESCRIPTION</h2>
<p><code>feh</code> is a light-weight, configurable and versatile image viewer. It is aimed at command line users, but can also be started from graphical file managers. Apart from viewing images, it can compile text and thumbnail listings, show (un)loadable files, set X11 backgrounds, and more.</p>
<p>Features include filelists, various image sorting modes, custom action scripts, and image captions. <code>feh</code> can be controlled by configurable keyboard and mouse shortcuts, terminal input and signals. When no file arguments or filelists are specified and <code>--start-at</code> is not used, <code>feh</code> displays all files in the current directory.</p>
<p>EXIF tags are supported either using exiv2 / exifgrep via <code>--info</code> (see the USAGE EXAMPLES section), or as a builtin feature by compiling <code>feh</code> with exif=1. In this build of <code>feh</code>, builtin EXIF support is available.</p> <h2>MODES</h2>
<p><code>feh</code> is based on various modes, which are selected at startup by command line options.</p>
<p>Slideshow mode is the default. It opens a window and displays the first image in it; the slideshow position can be advanced (or otherwise changed) using keyboard and mouse shortcuts. In slideshow mode, images can be deleted either from the filelist or from the disk, a changed filelist can also be saved to the disk and reopened at a later time. An image can also be read from stdin via &quot;feh -&quot;.</p>
<p>Montage mode forms a montage from the filelist. The resulting image can be viewed or saved, and its size can be limited by height, width or both.</p>
<p>Index mode forms an index print from the filelist. Image thumbnails are shown along with the filename, size and dimensions, printed using a truetype font of your choice. The resulting image can be viewed or saved, and its size can be limited by height, width or both.</p>
<p>Thumbnail mode is like index mode, but the mini-images are clickable and open the selected image in a new window.</p>
<p>Multiwindow mode shows images in multiple windows, instead of as a slideshow in one window. Don't use with a large filelist ;)</p>
<p>List mode doesn't display images. Instead, it outputs an <code>ls</code>-style listing of the files in the filelist, including image info such as size, number of pixels, type, etc. There is also a Customlist mode which prints image info in a custom format specified by a printf-like format string.</p>
<p><code>feh</code> can also list either all the loadable files in a filelist or all the unloadable files. This is useful for preening a directory.</p> <h2>SUPPORTED FORMATS</h2>
<p><code>feh</code> can open any format supported by imlib2, most notably jpeg, png, pnm, tiff, and bmp. The gif format is also supported, but only for static images. In case of animations, only the first frame will be shown.</p>
<p>When invoked with <code>--conversion-timeout</code> <var>timeout</var> (and a non-negative <var>timeout</var> value), <code>feh</code> also has limited support for various other file types by means of external conversion programs. If the dcraw binary is available, <code>feh</code> will use it to display the thumbnails embedded into RAW files provided by digital cameras and similar. If the ImageMagick convert binary is available, <code>feh</code> will use it to load file types such as svg, xcf, and otf.</p>
<p>(optional feature, disabled in this build) <code>feh</code> can use libmagic to only pass image files to Imlib2. When using <code>feh</code> with lots of non-image files (especially with Imlib2 version 1.6.x or 1.7.0), this can speed up the detection of non-image files significantly. If you think that Imlib2 can load a file which <code>feh</code> has determined to be likely not an image, set the environment variable &quot;FEH_SKIP_MAGIC&quot; to pass all files directly to Imlib2, bypassing this check. The environment variable's value does not matter, it just needs to be set.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-A</code>, <code>--action</code> [<var>flag</var>][[<var>title</var>]]<var>action</var></dt> 
<dd>Specify a shell command as an action to perform on the image. In slideshow or multiwindow mode, the action will be run when the <code>action_0</code> key (default: Return) is pressed. In list mode, it will be run for each file, and in loadable/unloadable mode, it will be run for each loadable/unloadable file, respectively. In thumbnail mode, clicking on an image will cause the action to run instead of opening the image. <p>If <var>flag</var> is &quot;;&quot;, <code>feh</code> will reload the current image instead of switching to the next one (slideshow mode) or closing the window (multiwindow mode) after executing the action. If [<var>title</var>] is specified (note the literal &quot;[&quot; and &quot;]&quot;), <code>--draw-actions</code> will display <var>title</var> instead of <var>action</var> in the action list. Note that <var>title</var> must not start with a space. If it does, the action is handled as if it did not have a title. This special case exists for backwards compatibility reasons and makes sure that actions like &quot;[ -L %F ] &amp;&amp; foo&quot; still work.</p> <p>The action will be executed by /bin/sh. Use format specifiers to refer to image info, see FORMAT SPECIFIERS for details. Example usage: &quot;feh -A &quot;mv -n %F ~/images/%N&quot; *&quot;.</p> </dd> 
<dt><code>--action1</code> .. <code>--action9</code> [<var>flag</var>][[<var>title</var>]]<var>action</var></dt> 
<dd>Extra actions which can be set and triggered using the appropriate number key.</dd> 
<dt><code>--auto-reload</code></dt> 
<dd>(optional feature, enabled in this build) automatically reload image when the underlying file changes. Note that auto-reload (if enabled in the build) is on by default. This option is only useful to re-enable auto-reload after it has been disabled by a preceding <code>--reload=0</code> option. <p>Automatic reload is not supported in montage, index, or thumbnail mode.</p> </dd> 
<dt><code>--auto-rotate</code></dt> 
<dd>(optional feature, available in this build) (deprecated in favor of Imlib2's auto-orientation support) Automatically rotate images based on EXIF data. Does not alter the image files. <p>Note that Imlib2 version 1.7.5+ performs auto-rotation by itself, so this option is obsolete on systems with Imlib2 version 1.7.5 or later. <code>feh</code> currently cannot detect this at runtime.</p> </dd> 
<dt><code>-Z</code>, <code>--auto-zoom</code></dt> 
<dd>Zoom pictures to screen size in fullscreen / fixed geometry mode.</dd> 
<dt><code>-x</code>, <code>--borderless</code></dt> 
<dd>Create borderless windows.</dd> 
<dt><code>--cache-size</code> <var>size</var></dt> 
<dd>Set imlib2 in-memory cache to <var>size</var> MiB. A higher cache size can significantly improve performance especially for small slide shows, however at the cost of increased memory consumption. <var>size</var> must be between 0 and 2048 MiB and defaults to 4.</dd> 
<dt><code>-P</code>, <code>--cache-thumbnails</code></dt> 
<dd>Enable thumbnail caching. Thumbnails are saved in $XDG_CACHE_HOME/thumbnails, which defaults to ~/.cache/thumbnails. Note that thumbnails are only cached if the configured thumbnail size does not exceed 256x256 pixels.</dd> 
<dt><code>-K</code>, <code>--caption-path</code> <var>path</var></dt> 
<dd>Path to directory containing image captions. This turns on caption viewing, and if captions are found in <var>path</var>, which is relative to the directory of each image, they are overlayed on the displayed image. E.g. with caption path &quot;captions/&quot;, and viewing image &quot;images/foo.jpg&quot;, the caption will be looked for in &quot;images/captions/foo.jpg.txt&quot;.</dd> 
<dt><code>--conversion-timeout</code> <var>timeout</var></dt> 
<dd><code>feh</code> can use ImageMagick to try converting unloadable files into a supported file format. As this can take a long time, it is disabled by default. Set <var>timeout</var> to a non-negative value to enable it. A positive value specifies after how many seconds conversion attempts should be aborted, zero causes <code>feh</code> to try indefinitely. Negative values restore the default by disabling conversion altogether.</dd> 
<dt><code>--class</code> <var>class</var></dt> 
<dd>Set the X11 class hint to <var>class</var>. Default: feh</dd> 
<dt><code>-L</code>, <code>--customlist</code> <var>format</var></dt> 
<dd>Don't display images, print image info according to <var>format</var> instead. See FORMAT SPECIFIERS.</dd> 
<dt><code>-G</code>, <code>--draw-actions</code></dt> 
<dd>Draw the defined actions and what they do at the top-left of the image.</dd> 
<dt><code>--draw-exif</code></dt> 
<dd>(optional feature, available in this build) display some EXIF information in the bottom left corner, similar to using <code>--info</code> with exiv2 / exifgrep.</dd> 
<dt><code>-d</code>, <code>--draw-filename</code></dt> 
<dd>Draw the file name at the top-left of the image.</dd> 
<dt><code>--draw-tinted</code></dt> 
<dd>Show overlay texts (as created by <code>--draw-filename</code> et al) on a semi-transparent background to improve their readability.</dd> 
<dt><code>--edit</code></dt> 
<dd>Enable basic editing of files. This makes rotation and mirroring (bound to &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;|&quot;, and &quot;_&quot; by default) change the underlying file and not just its displayed content.</dd> 
<dt><code>-f</code>, <code>--filelist</code> <var>file</var></dt> 
<dd>This option is similar to the playlists used by music software. If <var>file</var> exists, it will be read for a list of files to load, in the order they appear. The format is a list of image file names, absolute or relative to the current directory, one file name per line. <p>If <var>file</var> doesn't exist, it will be created from the internal filelist at the end of a viewing session. This is best used to store the results of complex sorts (<code>-Spixels</code> for example) for later viewing.</p> <p>Any changes to the internal filelist (such as deleting a file or it being pruned for being unloadable) will be saved to <var>file</var> when <code>feh</code> exits. You can add files to filelists by specifying them on the command line when also specifying the list.</p> <p>If <var>file</var> is &quot;-&quot;, <code>feh</code> will read the filelist from its standard input.</p> </dd> 
<dt><code>-e</code>, <code>--font</code> <var>font</var></dt> 
<dd>Set global font. Should be a truetype font, resident in the current directory or the font directory, and should be defined in the form fontname/size, like &quot;yudit/12&quot; (which is the default).</dd> 
<dt><code>-C</code>, <code>--fontpath</code> <var>path</var></dt> 
<dd>Specify <var>path</var> as extra directory in which to search for fonts; can be used multiple times to add multiple paths.</dd> 
<dt><code>--tap-zones</code></dt> 
<dd>Enable tap zones for previous/next file in slide show mode</dd> 
<dt><code>--force-aliasing</code></dt> 
<dd>Disable anti-aliasing for zooming, background setting etc.</dd> 
<dt><code>-I</code>, <code>--fullindex</code></dt> 
<dd>Same as index mode, but with additional information below the thumbnails. Works just like &quot;feh --index --index-info &quot;%n\n%S\n%wx%h&quot;&quot;. Enables MONTAGE MODE OPTIONS. <p>Note: This option needs to load all images to calculate the dimensions of the <code>feh</code> window, so when using it with many files it will take a while before a <code>feh</code> window is visible. Use <code>--preload</code> to get a progress bar.</p> </dd> 
<dt><code>-F</code>, <code>--fullscreen</code></dt> 
<dd>Make the window fullscreen. Note that in this mode, large images will always be scaled down to fit the screen, and <code>--zoom</code> <var>zoom</var> only affects smaller images and never scales larger than necessary to fit the screen size. The only exception is a <var>zoom</var> of 100, in which case images will always be shown at 100% zoom. <p>When combined with <code>--thumbnails</code>, this option only affects images opened from the thumbnail overview. The thumbnail list itself will still be windowed.</p> </dd> 
<dt><code>-g</code>, <code>--geometry</code> <var>width</var> <code>x</code> <var>height</var> | <code>+</code> <var>x</var> <code>+</code> <var>y</var> | <var>width</var> <code>x</code> <var>height</var> <code>+</code> <var>x</var> <code>+</code> <var>y</var></dt> 
<dd>Use a fixed window size as specified in the X-style geometry <var>string</var>, e.g. 640x480. An optional +x+y window offset can be specified. Combine with <code>--scale-down</code> to scale down larger images like in fullscreen mode. Note that this option does not enforce the window size; changing it by a tiling WM or manually is still possible. However, auto-resize remains disabled.</dd> 
<dt><code>-Y</code>, <code>--hide-pointer</code></dt> 
<dd>Hide the pointer (useful for slideshows).</dd> 
<dt><code>-B</code>, <code>--image-bg</code> <var>style</var></dt> 
<dd>Use <var>style</var> as background for transparent image parts and the like. Accepted values: default, checks, or an XColor (e.g. &quot;black&quot; or &quot;#428bdd&quot;). Note that some shells treat the hash symbol as a special character, so you may need to quote or escape it for the XColor code to work. In windowed mode, the default is checks (a checkered background so transparent image parts are easy to see). In fullscreen and background setting mode, <code>checks</code> is not accepted and the default is black.</dd> 
<dt><code>-i</code>, <code>--index</code></dt> 
<dd>Enable Index mode. Index mode is similar to montage mode, and accepts the same options. It creates an index print of thumbnails, printing the image name beneath each thumbnail. Index mode enables certain other options, see INDEX AND THUMBNAIL MODE OPTIONS and MONTAGE MODE OPTIONS.</dd> 
<dt><code>--info</code> [<var>flag</var>]<var>command_line</var></dt> 
<dd>Execute <var>command_line</var> and display its output in the bottom left corner of the image. Can be used to display e.g. image dimensions or EXIF information. Supports FORMAT SPECIFIERS. If <var>flag</var> is set to &quot;;&quot;, the output will not be displayed by default, but has to be enabled by the toggle_info key.</dd> 
<dt><code>--insecure</code></dt> 
<dd>When viewing files with HTTPS, this option disables all certificate checks. It allows images on sites with self-signed or expired certificates to be opened, but is no more secure than plain HTTP.</dd> 
<dt><code>-k</code>, <code>--keep-http</code></dt> 
<dd>When viewing files using HTTP, <code>feh</code> normally deletes the local copies after viewing, or, if caching, on exit. This option permanently stores them on disk, either in the directory specified by <code>--output-dir</code>, or in the current working directory.</dd> 
<dt><code>--keep-zoom-vp</code></dt> 
<dd>When switching images, keep zoom and viewport settings (zoom level and X, Y offsets)</dd> 
<dt><code>-l</code>, <code>--list</code></dt> 
<dd>Don't display images. Analyze them and display an <a href="/docs/linux/man/1-ls/">ls</a>(1) - style listing. Useful in scripts to hunt out images of a certain size/resolution/type etc.</dd> 
<dt><code>-U</code>, <code>--loadable</code></dt> 
<dd>Don't display images. Just print out their names if imlib2 can successfully load them. Returns false if at least one image failed to load. When combined with <code>--action</code>, the specified action will be run for each loadable image.</dd> 
<dt><code>--max-dimension</code> <var>width</var> x <var>height</var></dt> 
<dd>Only show images with width &lt;= <var>width</var> and height &lt;= <var>height</var>. If you only care about one parameter, set the other to 0 (or a negative value).</dd> 
<dt><code>-M</code>, <code>--menu-font</code> <var>font</var></dt> 
<dd>Use <var>font</var> (truetype, with size, like &quot;yudit/12&quot;) as menu font.</dd> 
<dt><code>--min-dimension</code> <var>width</var> x <var>height</var></dt> 
<dd>Only show images with width &gt;= <var>width</var> and height &gt;= <var>height</var>. If you only care about one parameter, set the other to 0.</dd> 
<dt><code>-m</code>, <code>--montage</code></dt> 
<dd>Enable montage mode. Montage mode creates a new image consisting of a grid of thumbnails of the images in the filelist. When montage mode is selected, certain other options become available. See MONTAGE MODE OPTIONS.</dd> 
<dt><code>-w</code>, <code>--multiwindow</code></dt> 
<dd>Disable slideshow mode. With this setting, instead of opening multiple files in slideshow mode, multiple windows will be opened; one per file.</dd> 
<dt><code>--no-conversion-cache</code></dt> 
<dd>When loading images via HTTP, ImageMagick or dcraw, <code>feh</code> will only load/convert them once and re-use the cached file on subsequent slideshow passes. This option disables the cache. It is also disabled when <code>--reload</code> is used. Use it if you rely on frequently changing files loaded via one of these sources. Note that it will impair performance.</dd> 
<dt><code>--no-jump-on-resort</code></dt> 
<dd>Don't jump to the first image after resorting the filelist.</dd> 
<dt><code>-N</code>, <code>--no-menus</code></dt> 
<dd>Don't load or show any menus.</dd> 
<dt><code>--no-screen-clip</code></dt> 
<dd>By default, window sizes are limited to the screen size. With this option, windows will have the size of the image inside them. Note that they may become very large this way, making them unmanageable in certain window managers.</dd> 
<dt><code>--no-xinerama</code></dt> 
<dd>(optional feature, enabled in this build) Disable Xinerama support.</dd> 
<dt><code>--on-last-slide</code> <code>hold</code> | <code>quit</code> | <code>resume</code></dt> 
<dd>Select behaviour when trying to select the next image on the last slide (or the previous image on the first slide) in a slide show. <p>With <code>hold</code>, <code>feh</code> will stop advancing images in this case and continue displaying the first/last image, respectively. This is intended for linear slide shows. Behaviour is unspecified when using other navigation commands than previous and next image.</p> <p><code>quit</code> will cause <code>feh</code> to quit when trying to advance past the last image in the slide show. This is the behavior of the obsolete <code>--cycle-once</code> option.</p> <p><code>resume</code> is the default behaviour: On the last (first) image, <code>feh</code> will wrap around to the first (last) image.</p> </dd> 
<dt><code>-j</code>, <code>--output-dir</code> <var>directory</var></dt> 
<dd>Save files to <var>directory</var> when using <code>--keep-http</code> or the save_image or save_filelist command. By default, files are saved in the current working directory.</dd> 
<dt><code>-p</code>, <code>--preload</code></dt> 
<dd>Preload images. This doesn't mean hold them in RAM, it means run through them and eliminate unloadable images first. Otherwise they will be removed as you flick through. This also analyses the images to get data for use in sorting, such as pixel size, type etc. A preload run will be automatically performed if you specify one of these sort modes.</dd> 
<dt><code>-q</code>, <code>--quiet</code></dt> 
<dd>Don't report non-fatal errors for failed loads. Verbose and quiet modes are not mutually exclusive, the first controls informational messages, the second only errors.</dd> 
<dt><code>-z</code>, <code>--randomize</code></dt> 
<dd>When viewing multiple files in a slideshow, randomize the file list before displaying. The list is re-randomized whenever the slideshow cycles (that is, transitions from last to first image).</dd> 
<dt><code>-r</code>, <code>--recursive</code></dt> 
<dd>Recursively expand any directories in the command line arguments to the content of those directories, all the way down to the bottom level.</dd> 
<dt><code>--no-recursive</code></dt> 
<dd>Don't recursively expand any directories. This is the default, but this option is useful to override themes containing <code>--recursive</code>.</dd> 
<dt><code>-R</code>, <code>--reload</code> <var>int</var></dt> 
<dd>Reload filelist and current image after <var>int</var> seconds. Useful for viewing HTTP webcams or frequently changing directories. (Note that filelist reloading is still experimental.) Set to zero to disable any kind of automatic reloading. <p>If an image is removed, <code>feh</code> will either show the next one or quit. However, if an image still exists, but can no longer be loaded, <code>feh</code> will continue to try loading it.</p> <p>Setting this option causes inotify-based auto-reload to be disabled. Reload is not supported in montage, index, or thumbnail mode.</p> </dd> 
<dt><code>-n</code>, <code>--reverse</code></dt> 
<dd>Reverse the sort order. Use this to invert the order of the filelist. E.g. to sort in reverse width order, use <code>-nSwidth</code>.</dd> 
<dt><code>-.</code>, <code>--scale-down</code></dt> 
<dd>Scale images to fit window geometry (defaults to screen size when no geometry was specified). Note that the window geometry is not updated when changing images at the moment. This option is recommended for tiling window managers. This option is ignored when in fullscreen and thumbnail list mode. <p>In tiling environments, this also causes the image to be centered in the window.</p> </dd> 
<dt><code>--scroll-step</code> <var>count</var></dt> 
<dd>Scroll <var>count</var> pixels whenever scroll_up, scroll_down, scroll_left or scroll_right is pressed. Note that this option accepts negative numbers in case you need to reverse the scroll direction. See KEYS CONFIG SYNTAX for how to reverse it permanently. Default: 20</dd> 
<dt><code>-D</code>, <code>--slideshow-delay</code> <var>float</var></dt> 
<dd>For slideshow mode, wait <var>float</var> seconds between automatically changing slides. Useful for presentations. Specify a negative number to set the delay (which will then be <var>float</var> * (-1)), but start <code>feh</code> in paused mode.</dd> 
<dt><code>-S</code>, <code>--sort</code> <var>sort_type</var></dt> 
<dd>Sort file list according to image parameters. Allowed sort types are: <code>name</code>, <code>none</code>, <code>filename</code>, <code>dirname</code>, <code>mtime</code>, <code>width</code>, <code>height</code>, <code>pixels</code>, <code>size</code>, <code>format</code>. For sort modes other than <code>name</code>, <code>none</code>, <code>filename</code>, <code>dirname</code>, or <code>mtime</code>, a preload run is necessary, causing a delay proportional to the number of images in the list. <p><code>mtime</code> starts with the most recently modified image. <code>width</code>, <code>height</code>, <code>pixels</code> and <code>size</code> start with the smallest. Use <code>--reverse</code> to sort by oldest or largest first.</p> <p>For <code>name</code>, <code>filename</code>, and <code>dirname</code> you can use <code>--version-sort</code> to sort numbers naturally, so that e.g. 10.jpg comes after 2.jpg.</p> <p><code>none</code> is the default; you can specify it explicitly to discard a sort mode that has been specified at an earlier point in the command line arguments.</p> </dd> 
<dt><code>-|</code>, <code>--start-at</code> <var>filename</var></dt> 
<dd>Start the filelist at <var>filename</var>. If no other files or filelists were specified on the command line, <code>feh</code> will first load all files from the directory in which <var>filename</var> resides. This way, it's possible to look at a specific image and use the next / prev keys to browse through the directory. See USAGE EXAMPLES for examples. If <var>filename</var> is a remote URL and no files or filelists were specified, <code>feh</code> will show <var>filename</var> and not attempt to load additional files or directories. <p>Note: If you use relative paths in your filelist, <var>filename</var> should also be a relative path. If you use absolute paths, it should also be an absolute path. If <code>feh</code> cannot find an exact match, it will compare basenames (filenames without the directory suffix). This may lead to mismatches if several files in your filelist have the same basename.</p> </dd> 
<dt><code>-T</code>, <code>--theme</code> <var>theme</var></dt> 
<dd>Load options from config file with name <var>theme</var> - see THEMES CONFIG SYNTAX for more info. Note that command line options always override theme options. The theme can also be set via the program name (e.g. with symlinks), so by default <code>feh</code> will look for a &quot;<code>feh</code>&quot; theme.</dd> 
<dt><code>-t</code>, <code>--thumbnails</code></dt> 
<dd>Same as Index mode, but the thumbnails are clickable image launchers. Note that <code>--fullscreen</code> and <code>--scale-down</code> do not affect the thumbnail window. They do, however, work for image windows launched from thumbnail mode. Also supports INDEX AND THUMBNAIL MODE OPTIONS as well as MONTAGE MODE OPTIONS.</dd> 
<dt><code>-~</code>, <code>--thumb-title</code> <var>string</var></dt> 
<dd>Set <var>title</var> for windows opened from thumbnail mode. See also FORMAT SPECIFIERS.</dd> 
<dt><code>-^</code>, <code>--title</code> <var>title</var></dt> 
<dd>Set window title. Applies to all windows except those opened from thumbnail mode. See FORMAT SPECIFIERS.</dd> 
<dt><code>-u</code>, <code>--unloadable</code></dt> 
<dd>Don't display images. Just print out their names if imlib2 can NOT successfully load them. Returns false if at least one image was loadable. When combined with <code>--action</code>, the specified action will be run for each unloadable file.</dd> 
<dt><code>-V</code>, <code>--verbose</code></dt> 
<dd>output useful information, progress bars, etc.</dd> 
<dt><code>-v</code>, <code>--version</code></dt> 
<dd>output version information and exit.</dd> 
<dt><code>--version-sort</code></dt> 
<dd>When combined with <code>--sort name</code>, <code>--sort filename</code>, or <code>--sort dirname</code>: use natural sorting for file and directory names. In this mode, filenames are sorted as an ordinary human would expect, e.g. &quot;2.jpg&quot; comes before &quot;10.jpg&quot;. Note that this option only has an effect when a sort mode is set using <code>--sort</code>.</dd> 
<dt><code>--window-id</code> <var>windowid</var></dt> 
<dd>Draw to an existing X11 window by its ID <var>windowid</var>. This option is intended for use with software such as xcreensaver or xsecurelock, which provide a window for other applications to draw into. Unexpected things will happen if you specify a window belonging to software which does not expect <code>feh</code> to draw into it or attempt to use options or keybindings which affect window attributes, such as full-screen mode.</dd> 
<dt><code>--xinerama-index</code> <var>monitor</var></dt> 
<dd>(optional feature, enabled in this build) Override <code>feh</code>'s idea of the active Xinerama monitor. May be useful in certain circumstances where the window manager places the feh window on Xinerama monitor A while <code>feh</code> assumes that it will be placed on monitor B. <p>In background setting mode: When used with any option other than <code>--bg-tile</code>: Only set wallpaper on <var>monitor</var>. All other monitors will be filled black/white. This is most useful in a Xinerama configuration with overlapping monitors. For instance, assume you have two overlapping displays (index 0 and 1), where index 0 is smaller. To center a background on the display with index 0 and fill the extra space on index 1 black/white, use &quot;--xinerama-index 0&quot; when setting the wallpaper.</p> <p>Use <code>xrandr --listmonitors</code> to determine how Xinerama monitor IDs map to screens/monitors in your setup.</p> </dd> 
<dt><code>--zoom</code> <var>percent</var> | <code>max</code> | <code>fill</code></dt> 
<dd>Zoom images by <var>percent</var> when in full screen mode or when window geometry is fixed. When combined with <code>--auto-zoom</code>, zooming will be limited to the specified <var>percent</var>. Specifying <code>max</code> is like setting <code>--auto-zoom</code>, using <code>fill</code> makes <code>feh</code> zoom the image like the <code>--bg-fill</code> mode.</dd> 
<dt><code>--zoom-step</code> <var>percent</var></dt> 
<dd>Zoom images in and out by <var>percent</var> (default: 25) when using the zoom keys and buttons.</dd>
</dl> <h2>MONTAGE MODE OPTIONS</h2>
<p>These additional options can be used for index, montage and (partially) thumbnail mode.</p>
<dl> 
<dt><code>-a</code>, <code>--alpha</code> <var>int</var></dt> 
<dd>When drawing thumbnails onto the background, set their transparency level to <var>int</var> (0 - 255).</dd> 
<dt><code>-b</code>, <code>--bg</code> <var>file</var> | <code>trans</code></dt> 
<dd>Use <var>file</var> as background for your montage. With this option specified, the montage size will default to the size of <var>file</var> if no size restrictions were specified. Alternatively, if <var>file</var> is &quot;trans&quot;, the background will be made transparent.</dd> 
<dt><code>-X</code>, <code>--ignore-aspect</code></dt> 
<dd>By default, the montage thumbnails will retain their aspect ratios, while fitting into thumb-width/-height. This options forces them to be the size set by <code>--thumb-width</code> and <code>--thumb-height</code>. This will prevent any empty space in the final montage.</dd> 
<dt><code>-H</code>, <code>--limit-height</code> <var>pixels</var></dt> 
<dd>Limit the height of the montage.</dd> 
<dt><code>-W</code>, <code>--limit-width</code> <var>pixels</var></dt> 
<dd>Limit the width of the montage, defaults to 800 pixels. <p>If both <code>--limit-width</code> and <code>--limit-height</code> are specified, the montage will be exactly <var>width</var> x <var>height</var> pixels in dimensions.</p> </dd> 
<dt><code>-o</code>, <code>--output</code> <var>file</var></dt> 
<dd>Save the created montage to <var>file</var>.</dd> 
<dt><code>-O</code>, <code>--output-only</code> <var>file</var></dt> 
<dd>Just save the created montage to <var>file</var> without displaying it.</dd> 
<dt><code>-s</code>, <code>--stretch</code></dt> 
<dd>Normally, if an image is smaller than the specified thumbnail size, it will not be enlarged. If this option is set, the image will be scaled up to fit the thumbnail size. Aspect ratio will be maintained unless <code>--ignore-aspect</code> is specified.</dd> 
<dt><code>-E</code>, <code>--thumb-height</code> <var>pixels</var></dt> 
<dd>Set thumbnail height.</dd> 
<dt><code>-y</code>, <code>--thumb-width</code> <var>pixels</var></dt> 
<dd>Set thumbnail width.</dd>
</dl> <h2>INDEX AND THUMBNAIL MODE OPTIONS</h2>
<p>In addition to MONTAGE MODE OPTIONS <code>--alpha</code>, <code>--bg</code>, <code>--limit-height</code>, <code>--limit-width</code>, <code>--output</code>, <code>--output-only</code>, <code>--thumb-height</code>, <code>--thumb-width</code>, the following options can be used.</p>
<dl> 
<dt><code>--index-info</code> <var>format</var></dt> 
<dd>Show image information based on <var>format</var> below thumbnails in index / thumbnail mode. See FORMAT SPECIFIERS. May contain newlines. Use &quot;--index-info ''&quot; to display thumbnails without any info text <p>Note: If you specify image-related formats (such as %w or %s), <code>feh</code> needs to load all images to calculate the dimensions of its own window. So when using them with many files, it will take a while before a <code>feh</code> window becomes visible. Use <code>--preload</code> to get a progress bar.</p> </dd> 
<dt><code>-@</code>, <code>--title-font</code> <var>font</var></dt> 
<dd>Set font to print a title on the index, if no font is specified, no title will be printed.</dd> 
<dt><code>-J</code>, <code>--thumb-redraw</code> <var>n</var></dt> 
<dd>Redraw thumbnail window every <var>n</var> images while generating thumbnails. Redrawing takes quite long, so the default is 10. Set <var>n</var> = 1 to update the thumbnail window immediately. With <var>n</var> = 0, there will only be one redraw once all thumbnails are loaded.</dd>
</dl> <h2>BACKGROUND SETTING</h2>
<p>In many desktop environments, <code>feh</code> can also be used as a background setter. Unless you pass the <code>--no-fehbg</code> option, it will write a script to set the current background to ~/.fehbg. So to have your background restored every time you start X, you can add &quot;~/.fehbg &amp;&quot; to your X startup script (such as ~/.xinitrc). Note that the commandline written to ~/.fehbg always includes the <code>--no-fehbg</code> option to ensure that it is not inadvertently changed by differences in X11 screen layout or similar.</p>
<p>Note that <code>feh</code> does not support setting the wallpaper of GNOME shell desktops. In this environment, you can use &quot;gsettings set org.gnome.desktop.background picture-uri file:///<var>path</var>&quot; instead.</p>
<p>For <code>--bg-center</code>, <code>--bg-fill</code>, and <code>--bg-max</code>, you can use <code>--geometry</code> to specify an offset from one side of the monitor instead of centering the image. Positive values will offset from the left/top side, negative values from the bottom/right. +0 and -0 are both valid and distinct values.</p>
<p>Note that all options except <code>--bg-tile</code> support Xinerama. For instance, if you have multiple monitors connected and use e.g. <code>--bg-center</code>, <code>feh</code> will center or appropriately offset the image on each monitor. You may even specify more than one file, in that case, the first file is set on monitor 0, the second on monitor 1, and so on. Use <code>xrandr --listmonitors</code> to determine how Xinerama monitor IDs map to screens / monitors in your setup.</p>
<p>Use <code>--no-xinerama</code> to treat the whole X display as one monitor when setting wallpapers. You may also use <code>--xinerama-index</code> to use <code>feh</code> as a background setter for a specific monitor.</p>
<dl> 
<dt><code>--bg-center</code></dt> 
<dd>Center the file on the background. If it is too small, it will be surrounded by a border as specified by <code>--image-bg</code>.</dd> 
<dt><code>--bg-fill</code></dt> 
<dd>Like <code>--bg-scale</code>, but preserves aspect ratio by zooming the image until it fits. Either a horizontal or a vertical part of the image will be cut off</dd> 
<dt><code>--bg-max</code></dt> 
<dd>Like <code>--bg-fill</code>, but scale the image to the maximum size that fits the screen with borders on one side. The border color can be set using <code>--image-bg</code>.</dd> 
<dt><code>--bg-scale</code></dt> 
<dd>Fit the file into the background without repeating it, cutting off stuff or using borders. But the aspect ratio is not preserved either</dd> 
<dt><code>--bg-tile</code></dt> 
<dd>Tile (repeat) the image in case it is too small for the screen</dd> 
<dt><code>--no-fehbg</code></dt> 
<dd>Do not write a ~/.fehbg file</dd>
</dl> <h2>FORMAT SPECIFIERS</h2>
<dl> 
<dt>%a</dt> 
<dd>Information about slideshow state (playing/paused)</dd> 
<dt>%f</dt> 
<dd>Image path/filename. Not supported in <code>--action</code> and <code>--info</code> due to lack of shell escapes (use %F instead).</dd> 
<dt>%F</dt> 
<dd>Escaped image path/filename for use in <code>--action</code>, <code>--info</code>, and other shell commands.</dd> 
<dt>%g</dt> 
<dd>w,h window dimensions in pixels (mnemonic: geometry)</dd> 
<dt>%h</dt> 
<dd>Image height</dd> 
<dt>%l</dt> 
<dd>Total number of files in filelist</dd> 
<dt>%L</dt> 
<dd>Temporary copy of filelist. Multiple uses of %L within the same format string will return the same copy.</dd> 
<dt>%m</dt> 
<dd>Current mode</dd> 
<dt>%n</dt> 
<dd>Image name. Not supported in <code>--action</code> and <code>--info</code> due to lack of shell escapes (use %N instead).</dd> 
<dt>%N</dt> 
<dd>Escaped image name for use in <code>--action</code>, <code>--info</code>, and other shell commands.</dd> 
<dt>%o</dt> 
<dd>x,y offset of top-left image corner to window corner in pixels</dd> 
<dt>%p</dt> 
<dd>Number of image pixels</dd> 
<dt>%P</dt> 
<dd>Number of image pixels in human-readable format with k/M (kilopixels / megapixels) suffix</dd> 
<dt>%r</dt> 
<dd>Image rotation. A half right turn equals pi.</dd> 
<dt>%s</dt> 
<dd>Image size in bytes</dd> 
<dt>%S</dt> 
<dd>Human-readable image size (kB / MB)</dd> 
<dt>%t</dt> 
<dd>Image format</dd> 
<dt>%u</dt> 
<dd>Number of current file</dd> 
<dt>%w</dt> 
<dd>Image width</dd> 
<dt>%v</dt> 
<dd><code>feh</code> version</dd> 
<dt>%V</dt> 
<dd>Process ID</dd> 
<dt>%z</dt> 
<dd>Current image zoom, rounded to two decimal places</dd> 
<dt>%Z</dt> 
<dd>Current image zoom, higher precision</dd> 
<dt>%%</dt> 
<dd>A literal %</dd>
</dl> <h2>CONFIGURATION</h2>
<p><code>feh</code> has three config files: themes for theme definitions, keys for key bindings and buttons for mouse button bindings. It will try to read them from $XDG_CONFIG_HOME/feh/, which (when XDG_CONFIG_HOME is unset) defaults to ~/.config/feh/. If the files are not found in that directory, it will also try /etc/feh/.</p>
<p>All config files treat lines starting with a &quot;#&quot; character as comments. Comments at the end of a line are not supported.</p> <h2>THEMES CONFIG SYNTAX</h2>
<p>.config/feh/themes allows the naming of option groups, called themes.</p>
<p>It takes entries of the form &quot;<var>theme options ...</var>&quot;, where <var>theme</var> is the name of the entry and <var>options</var> are the options which will be applied when the theme is used.</p>
<p>Note that the option parser does not behave like a normal shell: filename expansion and backslash escape sequences are not supported and passed to feh's option parser as-is. However, quoting of arguments is respected and can be used for arguments with whitespace. So, the sequence &quot;--info &quot;foo bar&quot;&quot; works as intended (that is, it display the string &quot;foo bar&quot;), whereas the option string &quot;--info foo\ bar&quot; will only display &quot;foo\&quot; and complain about the file bar not existing. Please keep this in mind when writing theme files.</p>
<p>An example entry is &quot;imagemap -rVq --thumb-width 40 --thumb-height 30 --index-info '%n\n%wx%h'&quot;.</p>
<p>You can use this theme in two ways. Either call &quot;<code>feh</code> -Timagemap *.jpg&quot;, or create a symbolic link to <code>feh</code> with the name of the theme you want it to use. For the example above, this would be &quot;ln -s `which <code>feh</code> ` ~/bin/imagemap&quot;. Now just run &quot;imagemap *.jpg&quot; to use these options.</p>
<p>Note that you can split a theme over several lines by placing a backslash at the end of an unfinished line. A single option-argument-pair must not span multiple lines. A single line must not be longer than 1023 characters, but there's no upper limit for the length of a theme.</p>
<p>Command line options always override theme options.</p> <h2>KEYS CONFIG SYNTAX</h2>
<p>.config/feh/keys defines key bindings. It has entries of the form &quot;<var>action</var> [<var>key1</var> [<var>key2</var> [<var>key3</var>]]]&quot;.</p>
<p>Each <var>key</var> is an X11 keysym name as shown by <a href="/docs/linux/man/1-xev/">xev</a>(1), like &quot;Delete&quot;. It may optionally start with modifiers for things like Control, in which case <var>key</var> looks like <var>mod</var>-<var>keysym</var> (for example &quot;C-Delete&quot; for Ctrl+Delete or &quot;C-1-Delete&quot; for Ctrl+Alt+Delete)</p>
<p>Available modifiers are <var>C</var> for Control, <var>S</var> for Shift and <var>1</var>, <var>4</var> for Mod1 and Mod4. To match an uppercase letter like &quot;S&quot; instead of &quot;s&quot;, the Shift modifier is not required.</p>
<p>Specifying an <var>action</var> without any keys unbinds it (i.e. the default bindings are removed).</p>
<p><i>Note:</i> Do not use the same keybinding for multiple actions. When binding an action to a new key (or mouse button), make sure to unbind it from its previous action, if present. <code>feh</code> does not check for conflicting bindings, so their behaviour is undefined.</p>
<p>For a list of the <var>action</var> names, see KEYS. Note that not all of the key names used there correspond to X11 keysyms. Most notably, page up (Prior / Page_Up), page down (Next / Page_Down) and the keypad keys (KP_*) do not.</p> <h2>KEYS</h2>
<p>The following actions and default key bindings can be used in an image window. (The strings in [square brackets] are the config action names). If <code>feh</code> is running inside a terminal and its standard input is not used for images or filelists, key input from the terminal is also accepted. However, terminal input support is currently limited to most alphanumeric characters (0-9 a-z A-Z and some more), arrow keys, return and backspace. The Alt (Mod1) modifier is also supported.</p>
<dl> 
<dt>a [toggle_actions]</dt> 
<dd>Toggle actions display (see <code>--draw-actions</code>)</dd> 
<dt>A [toggle_aliasing]</dt> 
<dd>Enable/Disable anti-aliasing</dd> 
<dt>c [toggle_caption]</dt> 
<dd>Caption entry mode. If <code>--caption-path</code> has been specified, then this enables caption editing. The caption at the bottom of the screen will turn yellow and can be edited. Hit return to confirm and save the caption, or escape to cancel editing. Note that you can insert an actual newline into the caption using ⟨Ctrl+return⟩.</dd> 
<dt>d [toggle_filenames]</dt> 
<dd>Toggle filename display (see <code>--draw-filename</code>)</dd> 
<dt>e [toggle_exif]</dt> 
<dd>(optional feature, available in this build) Toggle EXIF tag display</dd> 
<dt>f [toggle_fullscreen]</dt> 
<dd>Toggle fullscreen</dd> 
<dt>g [toggle_fixed_geometry]</dt> 
<dd>Enable/Disable automatic window resize when changing images.</dd> 
<dt>h [toggle_pause]</dt> 
<dd>Pause/Continue the slideshow. When it is paused, it will not automatically change slides based on <code>--slideshow-delay</code>.</dd> 
<dt>i [toggle_info]</dt> 
<dd>Toggle info display (see <code>--info</code>)</dd> 
<dt>k [toggle_keep_vp]</dt> 
<dd>Toggle zoom and viewport keeping. When enabled, <code>feh</code> will keep zoom and X, Y offset when switching images.</dd> 
<dt>L [save_filelist]</dt> 
<dd>Save the current filelist as &quot;feh_PID_ID_filelist&quot;. It is saved in the directory specified by <code>--output-dir</code>, if set, and in the current working directory otherwise.</dd> 
<dt>m [toggle_menu]</dt> 
<dd>Show menu. Use the arrow keys and return to select items, and ⟨escape⟩ to close the menu.</dd> 
<dt>n, ⟨space⟩, ⟨Right⟩ [next_img]</dt> 
<dd>Show next image. Selects the next image in thumbnail mode.</dd> 
<dt>o [toggle_pointer]</dt> 
<dd>Toggle pointer visibility</dd> 
<dt>p, ⟨BackSpace⟩, ⟨Left⟩ [prev_img]</dt> 
<dd>Show previous image. Selects the previous image in thumbnail mode.</dd> 
<dt>q, ⟨Escape⟩ [quit]</dt> 
<dd>Quit <code>feh</code></dd> 
<dt>r [reload_image]</dt> 
<dd>Reload current image. Useful for webcams</dd> 
<dt>s [save_image]</dt> 
<dd>Save the current image as &quot;feh_PID_ID_FILENAME&quot;. It is saved in the directory specified by <code>--output-dir</code>, if set, and in the current working directory otherwise.</dd> 
<dt>w [size_to_image]</dt> 
<dd>Change window size to fit current image size (plus/minus zoom, if set). In scale-down and fixed-geometry mode, this also updates the window size limits.</dd> 
<dt>x [close]</dt> 
<dd>Close current window</dd> 
<dt>z [jump_random]</dt> 
<dd>Jump to a random position in the current filelist</dd> 
<dt>Z [toggle_auto_zoom]</dt> 
<dd>Toggle auto-zoom.</dd> 
<dt>[, ] [prev_dir, next_dir]</dt> 
<dd>Jump to the first image of the previous or next sequence of images sharing a directory name in the current filelist. Use --sort dirname if you would like to ensure that all images in a directory are grouped together.</dd> 
<dt>&lt;, &gt; [orient_3, orient_1]</dt> 
<dd>rotate the image 90 degrees (counter)clockwise. <p>When <code>--edit</code> is used, this also rotates the image in the underlying file. Rotation is lossless, but may create artifacts in some image corners when used with JPEG images. Rotating in the reverse direction will make them go away. See <a href="/docs/linux/man/1-jpegtran/">jpegtran</a>(1) for more about lossless JPEG rotation. <i>Note:</i> <code>feh</code> assumes that this feature is used to normalize image orientation. For JPEG images, it will unconditionally set the EXIF orientation tag to 1 (&quot;0,0 is top left&quot;) after every rotation. See <a href="/docs/linux/man/1-jpegexiforient/">jpegexiforient</a>(1) for details on how to change this flag.</p> </dd> 
<dt>_ [flip]</dt> 
<dd>Vertically flip image. When <code>--edit</code> is used, this also flips the image in the underlying file (see above).</dd> 
<dt>| [mirror]</dt> 
<dd>Horizontally flip image. When <code>--edit</code> is used, this also flips the image in the underlying file (see above).</dd> 
<dt>0 .. 9 [action_0 .. action_9]</dt> 
<dd>Execute the corresponding action (0 = <code>--action</code>, 1 = <code>--action1</code> etc.)</dd> 
<dt>⟨Return⟩ [action_0]</dt> 
<dd>Run the command defined by <code>--action</code></dd> 
<dt>⟨Home⟩ [jump_first]</dt> 
<dd>Show first image</dd> 
<dt>⟨End⟩ [jump_last]</dt> 
<dd>Show last image</dd> 
<dt>⟨page up⟩ [jump_fwd]</dt> 
<dd>Go forward ~5% of the filelist</dd> 
<dt>⟨page down⟩ [jump_back]</dt> 
<dd>Go backward ~5% of the filelist</dd> 
<dt>+ [reload_plus]</dt> 
<dd>Increase reload delay by 1 second</dd> 
<dt>- [reload_minus]</dt> 
<dd>Decrease reload delay by 1 second</dd> 
<dt>⟨Delete⟩ [remove]</dt> 
<dd>Remove current file from filelist</dd> 
<dt>⟨Ctrl+Delete⟩ [delete]</dt> 
<dd>Remove current file from filelist and delete it</dd> 
<dt>⟨keypad Left⟩, ⟨Ctrl+Left⟩ [scroll_left]</dt> 
<dd>Scroll to the left</dd> 
<dt>⟨keypad Right⟩, ⟨Ctrl+Right⟩ [scroll_right]</dt> 
<dd>Scroll to the right</dd> 
<dt>⟨keypad up⟩, ⟨Ctrl+Up⟩ [scroll_up]</dt> 
<dd>Scroll up</dd> 
<dt>⟨keypad Down⟩, ⟨Ctrl+Down⟩ [scroll_down]</dt> 
<dd>Scroll down. Note that the scroll keys work without anti-aliasing for performance reasons; hit the render key after scrolling to anti-alias the image.</dd> 
<dt>⟨Alt+Left [scroll_left_page]⟩</dt> 
<dd>Scroll to the left by one page</dd> 
<dt>⟨Alt+Right [scroll_right_page]⟩</dt> 
<dd>Scroll to the right by one page</dd> 
<dt>⟨Alt+Up [scroll_up_page]⟩</dt> 
<dd>Scroll up by one page</dd> 
<dt>⟨Alt+Down [scroll_down_page]⟩</dt> 
<dd>Scroll down by one page</dd> 
<dt>R, ⟨keypad begin⟩ [render]</dt> 
<dd>Anti-alias the image. Opens the currently selected image in thumbnail mode.</dd> 
<dt>⟨keypad +⟩, ⟨Up⟩ [zoom_in]</dt> 
<dd>Zoom in</dd> 
<dt>⟨keypad -⟩, ⟨Down⟩ [zoom_out]</dt> 
<dd>Zoom out</dd> 
<dt>*, ⟨keypad *⟩ [zoom_default]</dt> 
<dd>Zoom to 100%</dd> 
<dt>/, ⟨keypad /⟩ [zoom_fit]</dt> 
<dd>Zoom to fit the window size</dd> 
<dt>! [zoom_fill]</dt> 
<dd>Zoom to fill the window size like <code>--bg-fill</code></dd>
</dl> <h3>MENU KEYS</h3>
<p>The following keys bindings are used for the <code>feh</code> menu:</p>
<dl> 
<dt>⟨Escape⟩ [menu_close]</dt> 
<dd>Close the menu</dd> 
<dt>⟨Up⟩ [menu_up]</dt> 
<dd>Highlight previous menu item</dd> 
<dt>⟨Down⟩ [menu_down]</dt> 
<dd>Highlight next menu item</dd> 
<dt>⟨Left⟩ [menu_parent]</dt> 
<dd>Highlight parent menu item</dd> 
<dt>⟨Right⟩ [menu_child]</dt> 
<dd>Highlight child menu item</dd> 
<dt>⟨Return⟩, ⟨space⟩ [menu_select]</dt> 
<dd>Select highlighted menu item</dd>
</dl> <h2>BUTTONS CONFIG SYNTAX</h2>
<p>.config/feh/buttons. This works like the keys config file: the entries are of the form &quot;<var>action</var> [<var>binding</var>]&quot;.</p>
<p>Each <var>binding</var> is a button number. It may optionally start with modifiers for things like Control, in which case <var>binding</var> looks like <var>mod</var>-<var>button</var> (for example C-1 for Ctrl + Left button).</p>
<p><i>Note:</i> Do not use the same button for multiple actions. <code>feh</code> does not check for conflicting bindings, so their behaviour is undefined. Either unbind the unwanted action, or bind it to another unused button. The order in which you bind / unbind does not matter, though.</p>
<p>For the available modifiers, see KEYS CONFIGURATION SYNTAX.</p> <h3>BUTTONS</h3>
<p>In an image window, the following buttons may be used (The strings in [square brackets] are the config action names). Additionally, all actions specified in the KEYS section can also be bound to a button.</p>
<dl> 
<dt>unbound [reload]</dt> 
<dd>Reload current image</dd> 
<dt>0 ⟨cursor movement while not panning, zooming, or similar⟩</dt> 
<dd>Does not have a default binding. By binding it to <code>quit</code>, you can turn feh into a simple screensaver.</dd> 
<dt>1 ⟨left mouse button⟩ [pan]</dt> 
<dd>pan the current image</dd> 
<dt>2 ⟨middle mouse button⟩ [zoom]</dt> 
<dd>Zoom the current image</dd> 
<dt>3 ⟨right mouse button⟩ [toggle_menu]</dt> 
<dd>Toggle menu</dd> 
<dt>4 ⟨mousewheel down⟩ [prev_img]</dt> 
<dd>Show previous image</dd> 
<dt>5 ⟨mousewheel up⟩ [next_img]</dt> 
<dd>Show next image</dd> 
<dt>Ctrl+1 [blur]</dt> 
<dd>Blur current image</dd> 
<dt>Ctrl+2 [rotate]</dt> 
<dd>Rotate current image</dd> 
<dt>unbound [zoom_in]</dt> 
<dd>Zoom in</dd> 
<dt>unbound [zoom_out]</dt> 
<dd>Zoom out</dd>
</dl> <h2>MOUSE ACTIONS</h2>
<p>Default Bindings: When viewing an image, mouse button 1 pans the image (moves it around) or, when only clicked, moves to the next image (slideshow mode only). Quick drags with less than 2px of movement per axis will be treated as clicks to aid graphics tablet users. Mouse button 2 zooms (click and drag left-&gt;right to zoom in, right-&gt;left to zoom out, click once to restore zoom to 100%) and mouse button 3 opens the menu.</p>
<p>Ctrl+Button 1 blurs or sharpens the image (drag left to blur, right to sharpen); Ctrl+Button 2 rotates the image around the center point.</p>
<p>A note about pan and zoom modes: In pan mode, if you reach a window border but haven't yet panned to the end of the image, <code>feh</code> will warp your cursor to the opposite border so you can continue panning.</p>
<p>When clicking the zoom button and immediately releasing it, the image will be back at 100% zoom. When clicking it and moving the mouse while holding the button down, the zoom will be continued at the previous zoom level. The zoom will always happen so that the pixel on which you entered the zoom mode remains stationary. So, to enlarge a specific part of an image, click the zoom button on that part.</p> <h2>SIGNALS</h2>
<p>In slideshow and multiwindow mode, <code>feh</code> handles the following signals:</p>
<dl> 
<dt><code>SIGUSR1</code></dt> 
<dd>Slideshow mode: switch to next image; reload current image if the slideshow consists of a single file. Multiwindow mode: reload all images.</dd> 
<dt><code>SIGUSR2</code></dt> 
<dd>Slideshow mode: switch to previous image; reload current image if the slideshow consists of a single file. Multiwindow mode: reload all images.</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<p>Here are some examples of useful option combinations. See also: ⟨https://feh.finalrewind.org/examples/⟩</p>
<dl> 
<dt>feh ~/Pictures</dt> 
<dd>Show all images in ~/Pictures</dd> 
<dt>feh -r ~/Pictures</dt> 
<dd>Recursively show all images found in ~/Pictures and subdirectories</dd> 
<dt>feh -rSfilename --version-sort ~/Pictures</dt> 
<dd>Same as above, but sort naturally. By default, feh will show files in the string order of their names, meaning e.g. &quot;foo 10.jpg&quot; will come before &quot;foo 2.jpg&quot;. In this case, they are instead ordered as a human would expect.</dd> 
<dt>feh -t -Sfilename -E 128 -y 128 -W 1024 ~/Pictures</dt> 
<dd>Show 128x128 pixel thumbnails, limit window width to 1024 pixels.</dd> 
<dt>feh -t -Sfilename -E 128 -y 128 -W 1024 -P -C /usr/share/fonts/truetype/ttf-dejavu/ -e DejaVuSans/8 ~/Pictures</dt> 
<dd>Same as above, but enable thumbnail caching and use a smaller font.</dd> 
<dt>feh -irFarial/14 -O index.jpg ~/Pictures</dt> 
<dd>Make an index print of ~/Pictures and all directories below it, using 14 point Arial to write the image info under each thumbnail. Save the image as index.jpg and don't display it, just exit. Note that this even works without a running X server</dd> 
<dt>feh --unloadable -r ~/Pictures</dt> 
<dd>Print all unloadable images in ~/Pictures, recursively</dd> 
<dt>feh -f by_width -S width --reverse --list .</dt> 
<dd>Write a list of all images in the directory to by_width, sorted by width (widest images first)</dd> 
<dt>feh -w ~/Pictures/holidays</dt> 
<dd>Open each image in ~/Pictures/holidays in its own window</dd> 
<dt>feh -FD5 -Sname ~/Pictures/presentation</dt> 
<dd>Show the images in .../presentation, sorted by name, in fullscreen, automatically change to the next image after 5 seconds</dd> 
<dt>feh -rSwidth -A &quot;mv %F ~/images/%N&quot; ~/Pictures</dt> 
<dd>View all images in ~/Pictures and below, sorted by width, move an image to ~/image/image_name when enter is pressed</dd> 
<dt>feh --start-at ~/Pictures/foo.jpg</dt> 
<dd>View all images in ~/Pictures, starting with foo.jpg. All other images are still in the slideshow and can be viewed normally</dd> 
<dt>feh --start-at ~/Pictures/foo.jpg ~/Pictures</dt> 
<dd>Same as above.</dd> 
<dt>feh --info &quot;exifgrep '(Model|DateTimeOriginal|FNumber|ISO|Flash)' %F | cut -d . -f 4-&quot; .</dt> 
<dd>Show some EXIF information, extracted by exifprobe/exifgrep</dd> 
<dt>feh --action 'rm %F' -rl --max-dimension 1000x800</dt> 
<dd>Recursively remove all images with dimensions below or equal to 1000x800 pixels from the current directory.</dd> 
<dt>feh -L '%w %h %f' | awk '{ if ($1 &gt; $2) { print $0 } }' | cut -d ' ' -f 3- | feh -f -</dt> 
<dd>Show landscape pictures (image width greater than height) in the current directory.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>When <code>--edit</code> is used, <code>feh</code> needs the <code>jpegtran</code> and <code>jpegexiforient</code> binaries (usually distributed in &quot;libjpeg-progs&quot; or similar) for lossless JPEG rotation.</p>
<p>To view images from URLs such as &quot;http://&quot;, <code>feh</code> must be compiled with libcurl support. It is enabled in this build.</p> <h2>KNOWN BUGS</h2>
<p>Imlib2 releases prior to 1.7.4 are unable to load gif, tiff, and webp images if the filename does not end with gif, tiff, or webp, respectively. Notably, this means that feh is unable to show gif, tiff, and webp images from stdin or network URLs on systems using an Imlib2 version older than 1.7.4.</p>
<p>Imlib2 releases 1.7.5+ automatically rotate images based on their EXIF tags. When combined with the <code>--auto-rotate</code> option, this causes images to be rotated twice and end up in an incorrect orientation. As a workaround, do not use <code>--auto-rotate</code> on systems with Imlib2 version 1.7.5 or later.</p>
<p>On systems with giflib 5.1.2, <code>feh</code> may be unable to load gif images. For affected mips, mipsel and arm devices, gif support is completely broken, while on x86 / x86_64 gifs can usually only be loaded if they are the first image in the filelist. This appears to be a bug in giflib, see ⟨https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=813729⟩ for details. Workaround: Use <code>--conversion-timeout 5</code> (or some other positive value) to load gifs with imagemagick instead, or downgrade to giflib 5.1.1, or upgrade to giflib 5.1.4.</p>
<p>While loading images using libcurl, <code>feh</code> will not react to key or mouse actions.</p>
<p>Thumbnail mode is somewhat inefficient, and because of that not nearly as fast as it could be.</p>
<p><code>--scale-down</code> does not take window decorations into account and may therefore make the window slightly too large.</p> <h3>REPORTING BUGS</h3>
<p>If you find a bug, please report it to ⟨derf+feh@finalrewind.org⟩ or via ⟨https://github.com/derf/feh/issues⟩.</p>
<p>Please include the feh version ⟨the output of &quot;feh --version&quot;⟩, steps to reproduce the bug and, if necessary, images to reproduce it. Note that <code>feh</code> is a hobby project, so bug reports may be addressed with significant delays.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1999, 2000 by Paul Duncan. Copyright (C) 1999, 2000 by Tom Gilbert and contributors. Copyright (C) 2010-2025 by Birte Kristina Friesel and contributors.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies of the Software and its documentation and acknowledgment shall be given in the documentation and software packages that this Software was used.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>Current developer: Birte Friesel ⟨derf@finalrewind.org⟩</p>
<p>Original author (no longer developing): Tom Gilbert ⟨feh_sucks@linuxbrit.co.uk⟩</p>
<p>Website: https://feh.finalrewind.org</p>
