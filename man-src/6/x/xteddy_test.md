---
title: "xteddy_test(6)"
name: "xteddy_test"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xteddy_test/"
description: "xteddy – cuddly teddy bear for your X Windows desktop."
---

<p>xteddy – cuddly teddy bear for your X Windows desktop.</p> <h2>SYNOPSIS</h2>
<pre><code>xteddy [ -wm -float -noquit -nocursor -F&lt;file&gt; ]
[ -geometry WIDTHxHEIGHT+X+Y -display SERVER ]
[ -h --help -v ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xteddy</i> is a cuddly teddy bear for your X Windows desktop.</p>
<p>Normally, <i>xteddy</i> just sits around doing nothing. After all, that's what teddy bears are for. Look at him, talk to him, place heavy windows on top of him, zap him around until he becomes dizzy, do what you like; he will always be your true (albeit virtual) friend.</p>
<p>You can move <i>xteddy</i> with the mouse by pointing at him and dragging him around. When clicked upon, he will pop up on top of all other windows. If you type &quot;q&quot; or &quot;Esc&quot; on him, he will exit (or, as I like to think of it, be tucked away in the file system until you need him next time).</p>
<p>That's it. But he's cute.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-wm</b></dt> 
<dd>Use the window manager. Normally, <i>xteddy</i> sets the override_redirect flag for his window, which will cause most window managers to ignore him. However, some window managers might have problems coping with a window that is nailed directly to the root. In that case, use this option. If possible, instruct your window manager not to put any title bar or window frame on the window, or <i>xteddy</i> will lose some of his charm.</dd> 
<dt><b>-float</b></dt> 
<dd>Float up on top of overlapping windows. This will make <i>xteddy</i> stay in sight at all times, so you won't lose him. However, this is a bit intrusive and quite unlike a real teddy bear, so it is not the default action.</dd> 
<dt><b>-noquit</b></dt> 
<dd>Disable the &quot;quit&quot; command (do not quit when typing &quot;q&quot; in the window, but of course still on explicit window kills or process kills). This might seem an unnecessary option, but if you use the -wm option <i>Xteddy</i> might keep receiving keyboard events even after the mouse has left his window. I you use the -wm option in conjunction with a click-to-type window manager, you would probably want to include this option.</dd> 
<dt><b>-nocursor</b></dt> 
<dd>Disable the X11 cursor over the <i>xteddy</i> window.</dd> 
<dt><b>-F,-f</b></dt> 
<dd>&lt; <i>file</i> &gt; Display another image instead of <i>xteddy.</i> <i>file</i> can be the full name of an image file which reasonably should contain a transparent background. If there is no such file in the current working directory <i>xteddy</i> searches in $(installation_prefix)/share/xteddy, where $(installation_prefix) is determined at compile time (for instance /usr/X11R6). If this fails by default /usr/share/xteddy is searched. Failing this, /usr/local/share/xteddy is searched. If there is no such file in these directories the following appendixes where appended to the given name: xpm, png, tif, jpg, jpeg, gif and pnm. These files will be searched in the three directories. If all files the last try is to append the extensions in upper cases. '-F' and '-f' are equivalent, and the space in '-f &lt;file&gt;' is optional.</dd>
</dl>
<p>If no `-F` parameter is given <b>file</b> equals to <i>xteddy</i> or more precisely to the name of the calling program. For instance if there is a symlink</p> <p><b>ln -s xteddy xpenguin</b></p> <p>then <b>file</b> equals to <i>xpenguin</i> and the appropriate pixmaps with the name <i>xpenguin</i> are searched for. <br/>
</p>
<dl> 
<dt><b>-geometry</b></dt> 
<dd>The standard X geometry specification. Only X and Y position requests are honored. Any height and width specifications will be ignored.</dd> 
<dt><b>-display</b></dt> 
<dd>Specify an X server other than the local display.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number and exit.</dd>
</dl> <h2>BEARS</h2>
<p>The cast of characters is currently: teddy xalex xbobo xbrummi xcherubino xduck xhedgehog xklitze xnamu xorca xpenguin xpuppy xruessel xteddy xtrouble.png xtrouble_large xtuxxy.</p> <h2>AUTHOR</h2>
<p>Stefan Gustavson, ISY-LiTH (stegu@itn.liu.se). <i>Xteddy</i> is distributed under the GNU General Public License.</p> <h2>BUGS</h2>
<p>The Desktop Manager in Sun CDE (Common Desktop Environment) does not like xteddy. Xteddy by default does not use the window manager, and so he shows up as a sticky window on all desktops. If you don't like this, and try to circumvent it by running him with the -wm option, move him by grabbing him by the tummy instead of by the title bar, and then move him partly off the screen, the image is lost and never redrawn again, so all you see is a silhouette of a teddy bear. I have no idea why this happens. If you know, please tell me, and if you can fix it, please do. If you run CDE on other platforms than Sun, please tell me if it works for you. CDE does something which xteddy does not handle properly, and since I have a Sun with CDE myself I would like to know what the problem is.</p>
<p>For most X servers, the -float option does not work properly if xteddy is moved partially off the screen. This is the X server's fault, not mine.</p>
<p>If two copies of <i>xteddy</i> are placed so they overlap, and both were run with the <i>-float</i> option, the X server will try to put each on top of the other in an endless loop, which looks very bad and takes a lot of CPU power.</p>
<p><i>Xteddy</i> does not make use of the X resource database. I just didn't get around to that.</p>
<p>Please send bug reports, fixes, suggestions, fan mail or or hacks to: stegu@itn.liu.se.</p>
