---

title: "i3lock(1)"
name: "i3lock"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3lock/"
description: "i3lock – improved screen locker"
---

<p>i3lock – improved screen locker</p>
 <h2>SYNOPSIS</h2>
<pre><code>i3lock [-v] [-n] [-b] [-i image.png] [-c color] [-t] [-p pointer] [-u] [-e] [-f]</code></pre><h2>RECOMMENDED USAGE</h2>
<p>xss-lock --transfer-sleep-lock -- i3lock --nofork</p>
<p>Using <b>xss-lock</b> ensures that your screen is locked before your laptop suspends.</p>
<p>Notably, using a systemd service file is not adequate, as it will not delay suspend until your screen is locked.</p>
 <h2>DESCRIPTION</h2>
<p><b>i3lock</b> is a simple screen locker like slock. After starting it, you will see a white screen (you can configure the color/an image). You can return to your screen by entering your password.</p>
 <h2>IMPROVEMENTS</h2>
<dl> 
<dt>•</dt> 
<dd>i3lock forks, so you can combine it with an alias to suspend to RAM (run &quot;i3lock &amp;&amp; echo mem &gt; /sys/power/state&quot; to get a locked screen after waking up your computer from suspend to RAM)</dd> 
<dt>•</dt> 
<dd>You can specify either a background color or a PNG image which will be displayed while your screen is locked.</dd> 
<dt>•</dt> 
<dd>You can specify whether i3lock should bell upon a wrong password.</dd> 
<dt>•</dt> 
<dd>i3lock uses PAM and therefore is compatible with LDAP, etc.   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Display the version of your <b>i3lock</b>  </dd> 
<dt><b>-n, --nofork</b></dt> 
<dd>Don't fork after starting.  </dd> 
<dt><b>-b, --beep</b></dt> 
<dd>Enable beeping. Be sure to not do this when you are about to annoy other people, like when opening your laptop in a boring lecture.  </dd> 
<dt><b>-u, --no-unlock-indicator</b></dt> 
<dd>Disable the unlock indicator. i3lock will by default show an unlock indicator after pressing keys. This will give feedback for every keypress and it will show you the current PAM state (whether your password is currently being verified or whether it is wrong).  </dd> 
<dt><b>-i </b><i>path</i><b>, <b>--image=</b></b><i><b>path</b></i></dt> 
<dd>Display the given PNG image instead of a blank screen.  </dd> 
<dt><b><b>--raw=</b></b><i><b>format</b></i></dt> 
<dd>Read the image given by --image as a raw image instead of PNG. The argument is the image's format as &lt;width&gt;x&lt;height&gt;:&lt;pixfmt&gt;. The supported pixel formats are: 'native', 'rgb', 'xrgb', 'rgbx', 'bgr', 'xbgr', and 'bgrx'. The &quot;native&quot; pixel format expects a pixel as a 32-bit (4-byte) integer in the machine's native endianness, with the upper 8 bits unused. Red, green and blue are stored in the remaining bits, in that order. <p><b>Example:</b></p> <pre>	--raw=1920x1080:rgb
    </pre> <p>You can use ImageMagick’s <i><a href="/docs/linux/man/1-convert/">convert</a>(1)</i> program to feed raw images into i3lock:</p>  <pre>	convert wallpaper.jpg RGB:- | i3lock --raw 3840x2160:rgb --image /dev/stdin
    </pre> <p>This allows you to load a variety of image formats without i3lock having to support each one explicitly.</p>  </dd> 
<dt><b>-c </b><i>rrggbb</i><b>, <b>--color=</b></b><i><b>rrggbb</b></i></dt> 
<dd>Turn the screen into the given color instead of white. Color must be given in 3-byte format: rrggbb (i.e. ff0000 is red).  </dd> 
<dt><b>-t, --tiling</b></dt> 
<dd>If an image is specified (via -i) it will display the image tiled all over the screen (if it is a multi-monitor setup, the image is visible on all screens).  </dd> 
<dt><b>-p </b><i>win|default</i><b>, <b>--pointer=</b></b><i><b>win|default</b></i></dt> 
<dd>If you specify &quot;default&quot;, <b>i3lock</b> does not hide your mouse pointer. If you specify &quot;win&quot;, <b>i3lock</b> displays a hardcoded Windows-Pointer (thus enabling you to mess with your friends by using a screenshot of a Windows desktop as a locking-screen).  </dd> 
<dt><b>-e, --ignore-empty-password</b></dt> 
<dd>When an empty password is provided by the user, do not validate it. Without this option, the empty password will be provided to PAM and, if invalid, the user will have to wait a few seconds before another try. This can be useful if the XF86ScreenSaver key is used to put a laptop to sleep and bounce on resume or if you happen to wake up your computer with the enter key.  </dd> 
<dt><b>-f, --show-failed-attempts</b></dt> 
<dd>Show the number of failed attempts, if any.  </dd> 
<dt><b>-k, --show-keyboard-layout</b></dt> 
<dd>Show the current keyboard layout.  </dd> 
<dt><b>--debug</b></dt> 
<dd>Enables debug logging. Note, that this will log the password used for authentication to stdout.  </dd>
</dl> <h2>DPMS</h2>
<p>The -d (--dpms) option was removed from i3lock in version 2.8. There were plenty of use-cases that were not properly addressed, and plenty of bugs surrounding that feature. While features are not normally removed from i3 and its tools, we felt the need to make an exception in this case.</p>
<p>Users who wish to explicitly enable DPMS only when their screen is locked can use a wrapper script around i3lock like the following:</p>

<pre>	#!/bin/sh
	revert() {
	  xset dpms 0 0 0
	}
	trap revert HUP INT TERM
	xset +dpms dpms 5 5 5
	i3lock -n
	revert
</pre>
<p>The -I (--inactivity-timeout=seconds) was removed because it only makes sense with DPMS.</p>
 <h2>SEE ALSO</h2>
<p><i>xss-lock(1)</i> - hooks up i3lock to the systemd login manager</p>
<p><i><a href="/docs/linux/man/1-convert/">convert</a>(1)</i> - feed a wide variety of image formats to i3lock</p>
 <h2>AUTHOR</h2>
<p>Michael Stapelberg &lt;michael+i3lock at stapelberg dot de&gt;</p>
