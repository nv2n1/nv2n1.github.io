---

title: "slim(1)"
name: "slim"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slim/"
description: "slim – Simple LogIn Manager"
---

<p><b>slim </b>- Simple LogIn Manager <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>slim [options] [&lt;arguments&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>SLiM is a lightweight login manager for X11, allowing the initialization of a graphical session by entering username and password in a login screen. It is desktop-agnostic and should work (suitably configured) with any session style.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-c</b> /path/to/config</b></dt> 
<dd>select a non-standard configuration file instead of /etc/slim.conf</dd> 
<dt><b><b>-d</b></b></dt> 
<dd>run as a daemon</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>do NOT run as a daemon</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>be systemd compatible by disabling consolekit support. This option does nothing if consolekit support has not been built in.</dd> 
<dt><b><b>-p</b> /path/to/theme</b></dt> 
<dd>display a preview of the theme. An already running X11 session is required for theme preview.</dd> 
<dt><b><b>-w</b> &lt;www&gt;x&lt;hhh&gt;</b></dt> 
<dd>set the size of the window used for theme preview. This option is only valid after a -p option</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>display a brief help message</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>display version information</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b><b>slim</b> <b>-d</b></b></dt> 
<dd>run <b>slim</b> in daemon mode</dd> 
<dt><b><b>slim</b> <b>-p</b> /usr/share/slim/themes/default <b>-w</b> 800x600</b></dt> 
<dd>preview of the default theme at low resolution</dd>
</dl> <h2>STARTING SLIM AT BOOT</h2>
<p>Please refer to the documentation of your Operating System to make <b>slim</b> automatically startup after the system boots. In particular, the method is very different between SysV, OpenRC, runit and systemd init processes.</p> <h2>CONFIGURATION</h2>
<p>Global configuration is stored in the /etc/slim.conf file. See the comments inside the file for a detailed explanation of the <i>options</i>.</p> <h2>USAGE AND SPECIAL USERNAMES</h2>
<p>When started, <b>slim</b> will show a login panel; enter the username and password of the user you want to login as.</p>
<p>Special usernames:</p>
<dl> 
<dt><b>console</b></dt> 
<dd>open an xterm login console. No password needed</dd> 
<dt><b>exit</b></dt> 
<dd>quit <b>slim</b>. No password needed. See the note in <b>BUGS</b><i>.</i></dd> 
<dt><b>halt</b></dt> 
<dd>shutdown the machine</dd> 
<dt><b>reboot</b></dt> 
<dd>reboot the machine</dd> 
<dt><b>suspend</b></dt> 
<dd>power-suspend the machine</dd>
</dl>
<p>See the configuration file for customizing the above commands. The 'halt' and 'reboot' commands need the root password, and hence may not work on systems where root login is disabled.</p>
<p>Shortcuts:</p>
<dl> 
<dt><b>F11</b></dt> 
<dd>executes a custom command (by default takes a screenshot)</dd> 
<dt><b>F1</b></dt> 
<dd>choose session type from session list.</dd>
</dl> <h2>BUGS</h2>
<p>When run as a daemon from OpenRC (and possibly other init systems), causing SLiM to quit can sometimes result in a blank screen and unresponsive computer. This includes when using the &quot;exit&quot; special username.</p>
<p>SLiM does not handle expired passwords and treats them as expired accounts.</p>
<p>Probably still a few more but I'm working on them.</p> <h2>AUTHORS</h2>
<p>Simone Rota &lt;sip@varlock.com&gt;</p>
<p>Johannes Winkelmann &lt;jw@tks6.net&gt;</p>
<p>Nobuhiro Iwamatsu &lt;iwamatsu@nigauri.org&gt;</p>
<p>Rob Pearce &lt;slim@flitspace.org.uk&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-slimlock/">slimlock</a></b>(1)</p>
<p>See the online documentation at the SLiM web site for further information on themes, FAQs, etc.</p>
