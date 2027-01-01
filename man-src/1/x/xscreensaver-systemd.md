---
title: "xscreensaver-systemd(1)"
name: "xscreensaver-systemd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-systemd/"
description: "xscreensaver-systemd – lock the screen upon suspend, and inhibit screen-blanking during video playback."
---

<p>xscreensaver-systemd – lock the screen upon suspend, and inhibit screen-blanking during video playback.</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-systemd [--verbose] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xscreensaver-systemd</i> program is a helper daemon launched by <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) for <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>elogind</b>(8) integration. It does two things:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>When the system is about to go to sleep (e.g., the laptop lid has just been closed) it locks the screen just <i>before</i> the system sleeps, by running <i>xscreensaver-command --suspend</i>. When the system wakes up again, it runs <i>xscreensaver-command --deactivate</i> to make the unlock dialog appear immediately. It does this through the <b><a href="/docs/linux/man/5-org-freedesktop-login1/">org.freedesktop.login1</a></b>(5) D-Bus interface.</dd> 
<dt><b>*</b></dt> 
<dd>When another process asks for the screen saver to be inhibited (e.g. because a video is playing) this program periodically runs <i>xscreensaver-command</i> <i>--deactivate</i> to keep the display un-blanked. It does this until that other program asks for it to stop, or exits. It does this through the <b>org.freedesktop.ScreenSaver</b>(5), <b>org.gnome.SessionManager</b>(5) and <b>org.kde.Solid.PowerManagement.PolicyAgent</b>(5) D-Bus interfaces.</dd>
</dl>
 <h2>BUGS</h2>
<p>Blanking-related problems take two forms: failing to connect to D-Bus; and other programs requesting stupid things.</p> <h3>D-BUS</h3>
<p>Only one program at a time can register with <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>elogind</b>(8) for screen-saver-related events, so if another screen saver is running as a part of the desktop environment, <i>xscreensaver-systemd</i> will be unable to launch. This program has workarounds for Gnome and KDE, but if you are using something else, that might be a problem.</p> <h3>CHROME &amp; CHROMIUM (101.0)</h3>
<dl> 
<dt><b>*</b></dt> 
<dd>Playing only audio in Chrome will prevent your screen from blanking. Chrome sends the exact same &quot;inhibit&quot; reason for audio as for video, so we can't tell them apart.</dd> 
<dt><b>*</b></dt> 
<dd>Chrome prevents your screen from blanking when playing short, looping videos. This means that your screen won't blank when Chrome is showing a Twitter page (because those animated GIFs aren't really GIFs, they are MP4s). This affects Tweetdeck as well. <p>The proper way to fix this would be for Chrome to stop inhibiting once a video loops. That way your multi-hour movie inhibits properly, but your looping GIF only inhibits for the first few seconds.</p> </dd>
</dl>
<p>Firefox does not have either of these problems.</p> <h3>MPLAYER (2:1.4)</h3>
<p>Makes no attempt to inhibit the screen saver. Use VLC instead.</p> <h3>MPV (0.33)</h3>
<p>Makes no attempt to inhibit the screen saver. Use VLC instead.</p> <h3>VARIOUS</h3>
<p>Most programs fail to re-enable screen blanking if they crash or are killed while playing. We try to detect when this has happened, but that might not work with all versions of systemd, resulting in screen blanking remaining permanently disabled. If that happens, killing and restarting <i>xscreensaver-systemd</i> is a workaround.</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-settings</b>(1), <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-bus/">sd-bus</a></b>(3), <b>elogind</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Martin Lucina and Jamie Zawinski. Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted, provided that the above copyright notice and this permission notice appear in all copies.</p>
<p>The software is provided &quot;as is&quot; and the author disclaims all warranties with regard to this software including all implied warranties of merchantability and fitness. in no event shall the author be liable for any special, direct, indirect, or consequential damages or any damages whatsoever resulting from loss of use, data or profits, whether in an action of contract, negligence or other tortious action, arising out of or in connection with the use or performance of this software.</p> <h2>AUTHOR</h2>
<p>Martin Lucina &lt;martin@lucina.net&gt;, 4-Jun-2019</p>
