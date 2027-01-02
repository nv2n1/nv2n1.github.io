---
title: "icewm-session-experimental(1)"
name: "icewm-session-experimental"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icewm-session-experimental/"
description: "icewm-session-experimental – icewm-session [OPTIONS]"
---

<h3>NAME</h3>
<pre> icewm-session - X.Org session manager provider with IceWM
</pre> <h3>SYNOPSIS</h3>
<p><b>icewm-session</b> [<i>OPTIONS</i>]</p> <h3>DESCRIPTION</h3>
<p>icewm-session is an implementation of a X.Org session manager and can be run from a X11 session setup. It runs <b>icewm</b> as default window manager and controls the life cycle of related support applications.</p> <h3>OPTIONS</h3> <h3>SPECIFIC OPTIONS</h3>
<dl> 
<dt><b>-c</b>, <b>--config=FILE</b></dt> 
<dd>Let IceWM load preferences from <i>FILE</i>.</dd> 
<dt><b>-t</b>, <b>--theme=FILE</b></dt> 
<dd>Let IceWM load the theme <i>FILE</i>.</dd> 
<dt><b>-i</b>, <b>--icewm=FILE</b></dt> 
<dd>Use <i>FILE</i> as the IceWM window manager.</dd> 
<dt><b>-o</b>, <b>--output=FILE</b></dt> 
<dd>Redirect all output to <i>FILE</i>. A leading tilde or environment variable is expanded.</dd> 
<dt><b>-a</b>, <b>--alpha</b></dt> 
<dd>Use a 32-bit visual for translucency.</dd> 
<dt><b>-b</b>, <b>--nobg</b></dt> 
<dd>Do not start icewmbg.</dd> 
<dt><b>-n</b>, <b>--notray</b></dt> 
<dd>Do not start icewmtray. This is only applicable if IceWM was explicitly configured to use an external icewmtray process.</dd> 
<dt><b>-s</b>, <b>--sound</b></dt> 
<dd>Also start icesound.</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace an existing window manager.</dd>
</dl> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-d</b>, <b>--display</b>=<i>DISPLAY</i></dt> 
<dd>Use <i>DISPLAY</i> to connect to the X server. If this option is missing then <i>DISPLAY</i> is read from the environment variable &quot;DISPLAY&quot;.</dd> 
<dt><b>--sync</b></dt> 
<dd>Use a slower synchronous mode communication with the <i>X11</i> server.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Give a list of all supported options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions and exit.</dd>
</dl> <h3>DEBUGGING OPTIONS</h3>
<dl> 
<dt><b>-v</b>, <b>---valgrind</b></dt> 
<dd>Let &quot;/usr/bin/valgrind&quot; run icewm. Thoroughly examines the execution of icewm.</dd> 
<dt><b>-g</b>, <b>---catchsegv</b></dt> 
<dd>Let &quot;/usr/bin/catchsegv&quot; run icewm. Gives a backtrace if icewm segfaults.</dd>
</dl> <h3>USAGE</h3>
<p>On startup icewm-session executes the following steps. From the file <i>env</i> in the configuration directory it loads additional environment variables, if that file exists. Then it will start <i>icewmbg</i> to manage root background colors and images. It may also start <i>icesound</i>, if this was enabled at configuration time. Then <i>icewm</i> is started.</p>
<p>If there exists an executable script <i>startup</i> in the configuration directory, it will be executed. It may contain commands to initialize X11 settings with <i>xset</i>, load keyboard configuration, start a compositing manager like <i>compton</i> and load system tray applications.</p>
<p>When icewm exits, icewm-session will execute a <i>shutdown</i> script, if it exists in the configuration directory. When this finishes, icewm-session will terminate icewm, icewmbg and icesound. Finally, icewm-session will exit.</p>
<p>If the icewm process crashes then icewm-session will attempt to restart it. If two such crashes occur in a short period, then icewm-session will attempt to popup a dialog using either <i>yad</i>, <i>xmessage</i>, <i>kdialog</i> or <i>zenity</i>. This dialog presents a choice between restarting icewm, starting a terminal, or abort execution of icewm-session.</p> <h3>ENVIRONMENT</h3>
<dl> 
<dt><b>ICEWM_OPTIONS</b></dt> 
<dd>A space separated list of options that will be added to the command line invocation of <i>icewm</i>. This can be set in the <i>env</i> file.</dd>
</dl> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b><a href="/docs/linux/man/5-icewm-env/">icewm-env</a></b>(5), <b><a href="/docs/linux/man/5-icewm-shutdown/">icewm-shutdown</a></b>(5), <b><a href="/docs/linux/man/5-icewm-startup/">icewm-startup</a></b>(5), <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
