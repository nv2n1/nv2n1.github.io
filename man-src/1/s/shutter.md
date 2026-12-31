---

title: "shutter(1)"
name: "shutter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shutter/"
description: "Shutter – Feature-rich Screenshot Tool"
---

<p>Shutter – Feature-rich Screenshot Tool</p> <h2>SYNOPSIS</h2>
<pre><code>shutter [options]</code></pre><h2>COPYRIGHT</h2>
<p>Shutter is Copyright (C) by Mario Kemper and Shutter Team</p> <h2>DESCRIPTION</h2>
<p><b>Shutter</b> is a feature-rich screenshot program. You can take a screenshot of a specific area, window, your whole screen, or even of a website - apply different effects to it, draw on it to highlight points, and then upload to an image hosting site, all within one window.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Example 1</dt> 
<dd>shutter -a -p=myprofile --min_at_startup</dd> 
<dt>Example 2</dt> 
<dd>shutter -s=100,100,300,300 -e</dd> 
<dt>Example 3</dt> 
<dd>shutter --window=.*firefox.*</dd> 
<dt>Example 4</dt> 
<dd>shutter --web=http://shutter-project.org/ -e</dd>
</dl> <h3>CAPTURE MODE OPTIONS</h3>
<dl> 
<dt><b>-s, --select=[X,Y,WIDTH,HEIGHT]</b></dt> 
<dd>Capture an area of the screen. Providing X,Y,WIDTH,HEIGHT is optional.</dd> 
<dt><b>-f, --full</b></dt> 
<dd>Capture the entire screen.</dd> 
<dt><b>-w, --window=[NAME_PATTERN]</b></dt> 
<dd>Select a window to capture. Providing a NAME_PATTERN (Perl-style regex) is optional.</dd> 
<dt><b>-a, --active</b></dt> 
<dd>Capture the current active window.</dd> 
<dt><b>-m, --menu</b></dt> 
<dd>Capture a menu.</dd> 
<dt><b>-t, --tooltip</b></dt> 
<dd>Capture a tooltip.</dd> 
<dt><b>--web=[URL]</b></dt> 
<dd>Capture a webpage. Providing an URL is optional.</dd> 
<dt><b>-r, --redo</b></dt> 
<dd>Redo last screenshot.</dd>
</dl> <h3>SETTINGS OPTIONS</h3>
<dl> 
<dt><b>-p, --profile=NAME</b></dt> 
<dd>Load a specific profile on startup.</dd> 
<dt><b>-o, --output=FILENAME</b></dt> 
<dd>Specify a filename to save the screenshot to (overwrites any profile-related setting). <p><b>Supported image formats:</b> You can save to any popular image format (e.g. jpeg, png, gif, bmp). Additionally it is possible to save to pdf, ps or svg.</p> <p><b>Please note:</b> There are several wildcards available, like</p>  <pre> %Y = year
 %m = month
 %d = day
 %T = time
 $w = width
 $h = height
 $name = multi-purpose (e.g. window title)
 $nb_name = like $name but without blanks in resulting strings
 $profile = name of current profile
 $R = random char (e.g. $RRRR = ag4r)
 %NN = counter
    </pre> <p>The string is interpretted by strftime. See &quot;man strftime&quot; for more examples.</p> <p><b>As an example:</b> shutter -f -e -o './%y-%m-%d_$w_$h.png' would create a file named '11-10-28_1280_800.png' in the current directory.</p> </dd> 
<dt><b>-d, --delay=SECONDS</b></dt> 
<dd>Wait n seconds before taking a screenshot.</dd> 
<dt><b>-c, --include_cursor</b></dt> 
<dd>Include cursor when taking a screenshot.</dd> 
<dt><b>-C, --remove_cursor</b></dt> 
<dd>Remove cursor when taking a screenshot.</dd>
</dl> <h3>APPLICATION OPTIONS</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints a brief help message and exits.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version information.</dd> 
<dt><b>--debug</b></dt> 
<dd>Prints a lot of debugging information to STDOUT.</dd> 
<dt><b>--clear_cache</b></dt> 
<dd>Clears cache, e.g. installed plugins, at startup.</dd> 
<dt><b>--min_at_startup</b></dt> 
<dd>Starts Shutter minimized to tray.</dd> 
<dt><b>--disable_systray</b></dt> 
<dd>Disables systray icon.</dd> 
<dt><b>-e, --exit_after_capture</b></dt> 
<dd>Exit after the first capture has been made. This is useful when using Shutter in scripts.</dd> 
<dt><b>-n, --no_session</b></dt> 
<dd>Do not add the screenshot to the session. This is useful when using Shutter in scripts.</dd>
</dl> <h2>BUG REPORTS</h2>
<p>If you find a bug in Shutter, you should report it. But first, you should make sure that it really is a bug, and that it appears in the latest version of Shutter.</p>
<p>The latest version is always available from: <b>https://github.com/shutter-project/shutter/releases</b></p>
<p>Once you have determined that a bug actually exists, please report it at github: <b>https://github.com/shutter-project/shutter/issues/new</b></p>
