---

title: "mate-session-save(1)"
name: "mate-session-save"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-session-save/"
description: "mate-session-save – End or save the current MATE session"
---

<p>mate-session-save – End or save the current MATE session</p> <h2>SYNOPSIS</h2>
<pre><code>mate-session-save [--logout] [--force-logout] [--logout-dialog] [--shutdown-dialog] [--gui] [--kill [--silent]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mate-session-save</b> program can be used from a MATE session to either end the current MATE session or save a snapshot of the currently running applications (but not both). This session will be later restored at your next MATE session.</p> <h2>USAGE</h2>
<p>The <b>--gui</b> option will report errors in dialog boxes instead of printing to stderr.</p>
<p>If called with the <b>--logout</b> option, the current MATE session will be ended, unless logging out has been inhibited by an application. The <b>--force-logout</b> option can be used to end the session regardless of the inhibition state.</p>
<p>When the <b>--logout-dialog</b> option is given, the standard dialog displaying logout options is displayed. When <b>--shutdown-dialog</b> option is given, the standard dialog displaying shutdown options is displayed.</p>
<p>The <b>--kill</b> and <b>--silent</b> options are deprecated. The <b>--kill</b> option is equivalent to the <b>--logout-dialog</b> option. If <b>--silent</b> is used with <b>--kill</b>, then it will behave as if <b>--logout</b> was used.</p>
<p>The session is not saved when <b>mate-session-save</b> is called with any of the options ending the session.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--logout</b></dt> 
<dd>Log out</dd> 
<dt><b>--force-logout</b></dt> 
<dd>Log out, ignoring any existing inhibitors</dd> 
<dt><b>--logout-dialog</b></dt> 
<dd>Show logout dialog</dd> 
<dt><b>--shutdown-dialog</b></dt> 
<dd>Show shutdown dialog</dd> 
<dt><b>--gui</b></dt> 
<dd>Use dialog boxes for errors</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.</dd>
</dl> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/mate-session-manager/issues</p> <h2>AUTHORS</h2> <h3>This Man Page has been updated/re-written for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>HISTORY</h2> <h3>This Manual was originally written for gnome-session by:</h3>
<pre>Miguel de Icaza &lt;miguel@helixcode.com&gt; (2000)
Vincent Untz &lt;vuntz@gnome.org&gt; (2009-2010)</pre> <h2>SEE ALSO</h2> <h3>Further information may also be available at: http://wiki.mate-desktop.org/docs</h3>
<p><b><a href="/docs/linux/man/1-mate-session-properties/">mate-session-properties</a>(1),</b> <b><a href="/docs/linux/man/1-mate-wm/">mate-wm</a>(1),</b> <b><a href="/docs/linux/man/1-mate-session/">mate-session</a>(1)</b></p>
