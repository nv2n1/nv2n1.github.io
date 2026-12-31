---

title: "im-launch(1)"
name: "im-launch"
section: "1"
letter: "i"
url: "/docs/linux/man/1-im-launch/"
description: "im-launch – launch input method and execute session program"
---

<p>im-launch – launch input method and execute session program</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>im-launch <i>SESSION-PROGRAM</i></b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The <b>im-launch</b> command is used to start a input method framework server daemon such as <b>ibus-daemon</b>, set up the appropriate environment variables for the client programs, and execute <i>SESSION-PROGRAM</i> such as <b>x-session-manager</b>.</p>
<p>This command is usually not invoked from the console of a normal user but is normally invoked by the <b>/etc/X11/Xsession.d/70im-config_launch</b>.</p>
 <h2>TROUBLESHOOT</h2>
<p>If you have any problem, see the output of:</p>
<p> <br/> journalctl -b -t im-config</p>
<p>If you experience problem around keyboard input, please file a bug report to the im-config package using reportbug(1) which automatically adds above output.</p>
<p>You can disable <b>im-config</b> as:</p>
<p> <br/> im-config -n none</p>
<p>You may need to configure system manually using <b>~/.xinputrc</b> etc.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-im-config/">im-config</a>(8),</b> <b>/usr/share/doc/im-config/README.Debian</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Aron Xu &lt;aron@debian.org&gt;, and Osamu Aoki &lt;osamu@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
