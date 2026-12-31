---

title: "startlxqt(1)"
name: "startlxqt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-startlxqt/"
description: "startlxqt – script to initialize and launch LXQt sessions"
---

<p>startlxqt – script to initialize and launch LXQt sessions</p> <h2>SYNOPSIS</h2>
<pre><code>startlxqt</code></pre><h2>DESCRIPTION</h2>
<p><b>startlxqt</b> is a shell script meant to initialize and launch LXQt sessions. It is as such similar to counterparts of other desktop environments like startlxde in LXDE or startxfce in XFCE.</p>
<p>Its main tasks are exporting environment variables, partly after performing corresponding checks, and launching <b>lxqt-session</b>, the LXQt session manager.</p>
<p>It is not meant to be run by users. Rather, it is invoked as backend, e. g. by script <b>startx</b> on virtual terminals or display managers like SDDM or LightDM, see section <i>EXAMPLE</i>.</p> <h2>FILES</h2>
<p><i>$XDG_DATA_DIRS/xsessions/lxqt.desktop</i></p>
<p>Desktop entry file stating startlxqt as binary needed to start LXQt sessions. Sourced e. g. by display managers.</p> <h2>BUGS</h2>
<p>None at the time of this writing. Bugs can be reported on https://github.com/lxqt/lxqt-session/issues.</p> <h2>EXAMPLE</h2>
<p>To start an LXQt session from a virtual terminal (virtual console) add a line</p>

<p>exec startlxqt</p>
<p>to file <i>~/.xinitrc</i>. An LXQt session will then be launched by running <b>startx</b>.</p>
<p>Display managers are making use of scripts like <b>startlxqt</b> automatically. Information about available desktop environments is provided by files <i>$XDG_DATA_DIRS/xsessions/*.desktop</i>, typically <i>/usr/share/xessions/*.desktop</i>. <br/> File <i>lxqt.desktop</i> provided by LXQt is stating <b>startlxqt</b> in key <i>Exec</i> while making sure the session manager <b>lxqt-session</b> does exist by stating it in key <i>TryExec</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lxqt-session/">lxqt-session</a></b>(1) <b>lxqt-wayland-session</b>(1) <b>startlxqtwayland</b>(1) <b><a href="/docs/linux/man/1-sddm/">sddm</a></b>(1)</p>
