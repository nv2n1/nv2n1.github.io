---
title: "xpenguins-stop(1)"
name: "xpenguins-stop"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpenguins-stop/"
description: "xpenguins – cute little penguins that walk along the tops of your windows"
---

<p>xpenguins – cute little penguins that walk along the tops of your windows</p> <h2>SYNOPSIS</h2>
<pre><code>xpenguins [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>XPenguins</i> is a program for animating cute cartoons/animals in your root window. By default it will be penguins - they drop in from the top of the screen, walk along the tops of your windows, up the side of your windows, levitate, skateboard, and do other similarly exciting things. Be careful when you move windows as the little guys squash easily. <i>XPenguins</i> is now themeable, so it is easy to select something else to animate instead of penguins, or even (with a little artistic talent) define your own; see the <b>THEMES</b> section below.</p> <h2>OPTIONS</h2>
<p>In all the following cases a double dash can be replaced by a single dash.</p>
<dl> 
<dt><b>-a, --no-angels</b></dt> 
<dd>Do not show any cherubim flying up to heaven when a toon gets squashed.</dd> 
<dt><b>-b, --no-blood</b></dt> 
<dd>Do not show any gory death sequences.</dd> 
<dt><b>-c </b><i>dir</i><b>, --config-dir </b><i>dir</i></dt> 
<dd>Look for config files and themes in this directory. The default is usually <i>/usr/share/xpenguins</i>.</dd> 
<dt><b>-d </b><i>display</i><b>, --display </b><i>display</i></dt> 
<dd>Send the toons to the specified X display. In the absence of this option, the display specified by the <b>DISPLAY</b> environment variable is used.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print out a message describing the available options.</dd> 
<dt><b>--defaults</b></dt> 
<dd>Skip reading from ~/.xpenguinrc</dd> 
<dt><b>--nomenu</b></dt> 
<dd>Do not show menu</dd> 
<dt><b>--nodoublebuffer</b></dt> 
<dd>Do not use double buffering</dd> 
<dt><b>--hidemenu</b></dt> 
<dd>Iconify menu at startup</dd> 
<dt><b>-i, --theme-info</b></dt> 
<dd>Print out the auxiliary information about a theme and exit. Use the <b>-t</b> option to select the theme to describe.</dd> 
<dt><b>--random-theme</b></dt> 
<dd>Start with a random theme.</dd> 
<dt><b>-l, --list-themes</b></dt> 
<dd>List the available themes, one on each line, and exit.</dd> 
<dt><b>-m </b><i>delay</i><b>, --delay </b><i>delay</i></dt> 
<dd>Set the delay between each frame in milliseconds. The default is defined by the theme.</dd> 
<dt><b>-n </b><i>number</i><b>, --penguins </b><i>number</i></dt> 
<dd>The number of toons to start, up to a maximum of 512. The default is defined by the theme.</dd> 
<dt><b>-p, --ignorepopups</b></dt> 
<dd>Toons fall through `popup' windows (those with the save-under attribute set), such as tooltips. Note that this also includes the KDE panel.</dd> 
<dt><b>-r, --rectwin</b></dt> 
<dd>Toons regard all windows as rectangular. This option results in faster calculation of window positions, but if you use one of those fancy new window managers with shaped windows then your toons might sometimes look like they're walking on thin air.</dd> 
<dt><b>-s, --squish</b></dt> 
<dd>Enable the penguins to be squished using any of the mouse buttons. Note that this disables any existing function of the mouse buttons on the root window.</dd> 
<dt><b>--lift number</b></dt> 
<dd>Lift penguins window number pixels, e.g. to keep above a panel.</dd> 
<dt><b>-t </b><i>theme</i><b>, --theme </b><i>theme</i></dt> 
<dd>Use the named theme. The default is <b>Penguins</b>. If the theme has spaces in its name then you can use underscores instead, or alternatively just put the name in double quotes. This option can be called multiple times to run several themes simultaneously.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress the exit message when an interrupt is received.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print out the current version number and quit.</dd> 
<dt><b>--all</b></dt> 
<dd>Load all available themes and run them simultaneously.</dd> 
<dt><b>--id </b><i>window</i></dt> 
<dd>Send toons to the window with this ID, instead of the root window or whichever window is appropriate for the current desktop environment. Note that the ID of X clients reported by <i>xwininfo</i> is rarely that of the foremost visible window that should be used here.</dd> 
<dt><b>--nice </b><i>loadaverage1 loadaverage2</i></dt> 
<dd>Start killing toons when the 1-min averaged system load exceeds <i>loadaverage1</i>; when it exceeds <i>loadaverage2</i> kill them all. The toons will reappear when the load average comes down. The load is checked every 5 seconds by looking in <i>/proc/loadavg</i>, so this option only works under unices that implement this particular pseudo file (probably just Linux). When there are no toons on the screen, <i>XPenguins</i> uses only a minuscule amount of CPU time - it just wakes up every 5 seconds to recheck the load.</dd> 
<dt><b>--changelog</b></dt> 
<dd>Show ChangeLog</dd> 
<dt><b>--selfrep</b></dt> 
<dd>Put source in the form of a gzipped tar file on stdout.</dd>
</dl> <h2>THEMES</h2>
<p>The system themes are usually kept in <i>/usr/share/xpenguins/themes</i>, and these can be augmented or overridden by the user's themes in <i>$HOME/.xpenguins/themes</i>. Each theme has its own subdirectory which to be valid must contain a file called <i>config</i>. The name of the theme is taken from the directory name, although because many install scripts choke on directory names containing spaces, all spaces in a theme name are represented in the directory name by underscores. Any directory name containing spaces is inaccessible by <i>xpenguins</i>.</p>
<p>In addition to the <i>config</i> file, the theme directory contains the toon images that make up the theme in the form of <i>xpm image files</i>. Additionally, there should be an <i>about</i> file which gives information on the creator of the theme, the license under which it is distributed and various other things. This file is principally for use by <i>xpenguins_applet</i>, an applet for <i>GNOME</i> that allows different themes to be selected at the click of a button.</p>
<p>The <i>config</i> file has a reasonably straightforward format. You can either read this rather terse description of it or you can have a look at the config file for the default <b>Penguins</b> theme, which is usually installed at <i>/usr/share/xpenguins/themes/Penguins/config</i>, and is reasonably well commented. We'll first establish some simple terminology. Say you have a Farmyard theme with cows and sheep. The cows and sheep are types of <b>toon</b>, while the various things they get up to (walking, mooing and so on) are termed <b>activities</b>. Each <b>activity</b> has its own <i>xpm image file</i>, in which the <b>frames</b> of the animation are laid out horizontally. Some activities (notably walking) use different images depending on the <b>direction</b> the toon is moving in. In this case the frames for the two directions are laid out one above the other in the image.</p>
<p>As in shell scripts, comments are initiated with the <b>#</b> character and hide the remainder of the line. The format is entirely free except that there is an arbitrary limit on the length of a line of 512 characters. Spaces, tabs and newlines all count equally as white space. Data is entered as a sequence of <b>key value</b> pairs, all separated by white space. Neither the <b>keys</b> nor the <b>values</b> are case sensitive, except where the <b>value</b> is a filename. The following <b>keys</b> are understood:</p>
<dl> 
<dt><b>delay </b><i>delay</i></dt> 
<dd>Set the recommended delay between frames in milliseconds.</dd> 
<dt><b>toon </b><i>toon</i></dt> 
<dd>Begin defining a new toon called <i>toon</i>. If only one type of toon is present in the theme then this key may be omitted.</dd> 
<dt><b>number </b><i>number</i></dt> 
<dd>Set the default number of toons of the current type to start.</dd> 
<dt><b>define </b><i>activity</i></dt> 
<dd>Begin defining an <i>activity</i> for the current toon. The currently understood activities are <b>walker</b>, <b>faller</b>, <b>tumbler</b>, <b>climber</b>, <b>floater</b>, <b>runner</b>, <b>explosion</b>, <b>squashed</b>, <b>zapped</b>, <b>splatted</b>, <b>angel</b>, <b>exit</b> and <b>action?</b>, where <b>?</b> is a number between <b>0</b> and <b>6</b>. Once you've seen the program in action you should be able to guess which is which. A valid theme must contain at least <b>walkers</b> and <b>fallers</b>. Additionally, you may define a default activity (with <b>define default</b>); any properties (such as <b>width</b> and <b>speed</b>) set here are then adopted by the activities defined from then on, if they do not themselves explicitly define those properties. After an activity has been declared with <b>define</b>, the following properties may be assigned:</dd> 
<dt><b>pixmap</b><i> xpmfile</i></dt> 
<dd>The file containing the image data for the activity. Note that you may not set a <b>default</b> pixmap.</dd> 
<dt><b>width</b><i> width</i></dt> 
<dd>The width of each frame of the animation in pixels.</dd> 
<dt><b>height</b><i> height</i></dt> 
<dd>The height of each frame of the animation in pixels.</dd> 
<dt><b>frames</b><i> frames</i></dt> 
<dd>The number of frames in the animation.</dd> 
<dt><b>directions</b><i> directions</i></dt> 
<dd>The number of directions for the activity (can be 1 or 2).</dd> 
<dt><b>speed</b><i> speed</i></dt> 
<dd>The initial speed of the toon when engaged in this activity, in pixels per frame.</dd> 
<dt><b>acceleration</b><i> acceleration</i></dt> 
<dd>The rate at which the speed increases, in pixels per frame squared. This property is not utilised by all activities.</dd> 
<dt><b>terminal_velocity</b><i> terminal_velocity</i></dt> 
<dd>The maximum speed in pixels per frame, again not utilised by all activities.</dd> 
<dt><b>loop</b><i> loop</i></dt> 
<dd>Only understood by the <b>actions</b>; indicates how many times to repeat the action. If negative, then the probility of stopping the action every time the action is complete is -1/<i>loop</i>.</dd>
</dl>
<p>Some notes regarding the various activities. If you design a new theme, feel free to make the <b>splatted</b>, <b>squashed</b>, <b>zapped</b> and <b>exit</b> animations as gory and bloody as you like, but please keep the <b>explosion</b> activity nice and tame; that way those of a nervous disposition can employ the <b>--no-blood</b> option which replaces all these violent deaths with a tasteful explosion that wouldn't offend your grandmother. Xpm images files are a factor of two smaller if you can limit the number of colours in the image such that only one character need be used to represent each colour; this also makes <i>XPenguins</i> start up much more rapidly. Rarely are more than 64 colours required.</p>
<p>So that's about it for the <i>config</i> file, now for the <i>about</i> file. This is very simple. Again comments are initialised by a <b>#</b>. An entry consists of a <b>key</b> at the start of a line, followed by the corresponding <b>value</b> which is read up to the next newline. The following <b>keys</b> are understood, although none are compulsory.</p>
<dl> 
<dt><b>artist</b></dt> 
<dd>Used to list the artist(s) who created the original images.</dd> 
<dt><b>maintainer</b></dt> 
<dd>The person who compiled the images into an <i>XPenguins</i> theme. It is useful if an email address can also be provided.</dd> 
<dt><b>date</b></dt> 
<dd>The date when the theme was last modified. My preferred format is <i>day of the month</i>, <i>name of the month in english</i>, <i>full year</i>. For example: 24 April 2001.</dd> 
<dt><b>icon</b></dt> 
<dd>The name of an image file that can be used as an icon for the theme; XPM and PNG are suitable formats.</dd> 
<dt><b>license</b></dt> 
<dd>The name of the license under which the theme is distributed (e.g. GPL).</dd> 
<dt><b>copyright</b></dt> 
<dd>The year and holder of the copyright.</dd> 
<dt><b>comment</b></dt> 
<dd>Any other essential information, such as the theme's web site, as brief as possible. <p>Please test any <i>about</i> files you create by looking at how the information is displayed by the <i>xpenguins_applet</i> program.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Hogan &lt;R.J.Hogan@reading.ac.uk&gt;.</p> <h2>CREDITS</h2>
<p>Inspiration provided by Rick Jansen &lt;rick@sara.nl&gt; in the form of the classic <i>xsnow</i>. Most penguin images were taken from <i>Pingus</i>, a free lemmings clone that can be found at &lt;http://pingus.seul.org/&gt;; these images were designed by Joel Fauche &lt;joel.fauche@wanadoo.fr&gt; and Craig Timpany &lt;timpany@es.co.nz&gt;. Additional images in version 2 by Rob Gietema &lt;tycoon@planetdescent.com&gt; and Robin Hogan.</p> <h2>NOTES</h2>
<p><i>XPenguins</i> can load an X server and/or network (although the CPU time used is small), and if a large number of penguins are spawned then they may begin to flicker, depending on the speed of the X server.</p>
<p>The <i>xpenguins</i> homepage is located at:</p>
<p>version &lt; 3.0: http://xpenguins.seul.org/</p>
<p>version &gt;= 3.0: https://www.ratrabbit.nl/ratrabbit/software/xpenguins and https://sourceforge.net/projects/xpenguins/</p> <h2>BUGS</h2>
<p>If there are icons drawn on the root window then the toons will erase them when they walk over them, although an expose event will be sent to the window every second to redraw them.</p>
<p>Since version 3.0, <i>xpenguins</i> uses, if possible, a transparent, click-through window to draw it's toons. The --squish flag does not function in this mode.</p>
<p>The behaviour of the menu is not well defined when the same theme name is used more than once.</p> <h2>FILES</h2>
<p>User defined themes: $HOME/.xpenguins/themes/* <br/> System themes: /usr/share/xpenguins/themes/* <br/> Remember used flags: $HOME/.xpenguinsrc <br/> /proc/loadavg</p> <h2>SEE ALSO</h2>
<p>xsnow(6), xroach(1), <a href="/docs/linux/man/1-xwininfo/">xwininfo</a>(1), pingus(6)</p>
