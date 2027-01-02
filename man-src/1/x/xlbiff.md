---
title: "xlbiff(1)"
name: "xlbiff"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xlbiff/"
description: "xlbiff – mail notification pop-up with configurable message scans"
---

<p>xlbiff – mail notification pop-up with configurable message scans</p> <h2>SYNOPSIS</h2>
<pre><code>xlbiff [ -option ... ] [ mail_file_or_imap_server ]</code></pre><h2>DESCRIPTION</h2>
<p>Is “you have mail” not quite enough detail? Is a per-message notification too much? Welcome to <b>xlbiff</b>, the X Literate Biff.</p>
<p><b>xlbiff</b> presents enough information to tell you: Is this new mail worth reading right now? And it stops distracting you once you decide.</p>
<p><b>xlbiff</b> waits in the background, monitoring your mailbox file or IMAP server (or running any state-monitoring script you configure). When a new message arrives, it invokes the MH <b><a href="/docs/linux/man/1-scan/">scan</a></b>(1) command (or any status-generating script) and pops up a window with the output. If more mail arrives (or the monitored state changes), <b>xlbiff</b> scans again and resizes its preview window accordingly.</p>
<p>You can customize <a href="/docs/linux/man/1-scan/">scan</a>(1) to show any header and/or content; by default <b>xlbiff</b> displays the <i>From</i>, <i>Subject</i> and beginning of the message content. <b>xlbiff</b> can also beep or play a custom sound.</p>
<p>Clicking the left mouse button anywhere in the window causes it to vanish. It will also vanish if the mailbox becomes empty. <b>xlbiff</b> stays out of your way when there is no new mail and pops up only when something requests your attention.</p>
<p>Features:</p>
<dl> 
 
<dd>• occupies no screen real estate until mail comes in</dd> 
 
<dd>• supports scripts for checking mail</dd> 
 
<dd>• has configurable screen location, color, and font</dd> 
 
<dd>• can notify by bell, sound file and/or keyboard LED</dd> 
 
<dd>• shows all new messages in one, easy-to-dismiss window</dd> 
 
<dd>• lets you click anywhere on it; no trying to select a tiny “x”</dd>
</dl> <h2>GETTING STARTED</h2>
<p>If your new mail arrives in a local mail file in the usual system directory:</p>
 <pre>xlbiff
</pre> <p>If your mail file is in a different location, you will need to specify the filename:</p>
 <pre>xlbiff ~/Mailbox
</pre> <p>If your mail is on an IMAP server, specify the server's name:</p>
 <pre>xlbiff imap.example.com
</pre> <p>Whichever way you start xlbiff, if you have new mail, it should pop up a window displaying summary lines for the new messages. (If you don't have new mail, you won't see any window, which is how <b>xlbiff</b> tries to stay out of your way.) The window will stay visible until you click it away or read the new mail.</p>
<p>You may need an entry in <i>~/.netrc</i> to provide login credentials for the IMAP server of your mail provider. The format of this file is described in <b>mailbox-preview</b>(1).</p>
<p>When you have the correct options to <b>xlbiff</b> figured out, you will probably want to run it in the background or start it at the beginning of your X session.</p> <h2>OPTIONS</h2>
<p><b>xlbiff</b> accepts all of the standard X Toolkit command line options along with the additional options listed below:</p>
<dl> 
<dt><b>-file</b> <i>file_or_server_name</i></dt> 
<dd>This option specifies the name of the file or IMAP server that should be monitored. By default, it watches file /var/mail/<i>username</i>, where <i>username</i> is your login name.</dd>
<dd>If given the name of an IMAP server, <b>xlbiff</b>, assisted by its default <i>checkCommand/scanCommand</i> script <b>mailbox-preview</b>(1), will peek at your new messages on this server.</dd> 
 
<dd>The <b>-file</b> is optional; a non-option argument will be treated the same.</dd></dl>
<dl> 
<dt><b>-bottom</b></dt> 
<dd>This option tells <b>xlbiff</b> to realize/unrealize() the output window instead of using XtPopup/down(). This has the effect of causing the window manager to reposition the window each time it pops up, and is useful for when you specify negative Y coordinates, i.e., at the bottom of the screen. Running <b>xlbiff</b> in this situation without -bottom would cause new lines to run off the bottom edge of the screen.</dd> 
<dt><b>+bottom</b></dt> 
<dd>Opposite of -bottom.</dd> 
<dt><b>-rows</b> <i>height</i></dt> 
<dd>This option specifies the maximum height, in lines of text, of the <b>xlbiff</b> window. The default is 20.</dd> 
<dt><b>-columns</b> <i>width</i></dt> 
<dd>This option specifies the maximum width, in characters, of the <b>xlbiff</b> window. The default is 80.</dd> 
<dt><b>-resetSaver</b></dt> 
<dd>If this option is set, <b>xlbiff</b> will reset the screen saver when new mail comes in. This is useful if you're doing something near your workstation but not on it.</dd> 
<dt><b>+resetSaver</b></dt> 
<dd>Opposite of -resetSaver.</dd> 
<dt><b>-update</b> <i>seconds</i></dt> 
<dd>This option specifies the frequency in seconds at which <b>xlbiff</b> should update its display. The default is 15 seconds.</dd> 
<dt><b>-fade</b> <i>seconds</i></dt> 
<dd>Number of seconds to wait before popping window back down. This option can be used to monitor events of non-lasting importance, such as syslog. The default value of 0 disables the <b>fade</b> option.</dd> 
<dt><b>-led</b> <i>ledNum</i></dt> 
<dd>This option specifies a keyboard LED to light up when there is mail waiting in the <i>file.</i> The default is zero (do not light a LED).</dd> 
<dt><b>-ledPopdown</b></dt> 
<dd>This option indicates that the LED should be turned off when xlbiff is popped down. Ordinarily the LED stays lit to remind one of awaiting mail. This option has no effect if the -led option is disabled.</dd> 
<dt><b>+ledPopdown</b></dt> 
<dd>Opposite of -ledPopdown.</dd> 
<dt><b>-refresh</b> <i>seconds</i></dt> 
<dd>This option specifies the number of seconds to wait before re-posting the mail window after you acknowledge it, and it still contains the same mail. The default is 0 (no refresh). A useful value for this is 1800 (30 minutes).</dd> 
<dt><b>-mailerCommand</b> <i>command</i></dt> 
<dd>Specifies the command to invoke when the mailer() action, described below, is activated. Due to mailbox consistency considerations, the mailerCommand should not exit before it is finished with the mailbox, i.e., it should not run its command in the background.</dd>
<dd>Example <b>mailerCommand</b> values:</dd></dl> <pre>xterm -e alpine
emacsclient --eval '(mh-rmail)' --suppress-output
</pre> <dl> 
 
<dd>There is no default <b>mailerCommand</b>.</dd>
</dl>
<dl> 
<dt><b>-scanCommand</b> <i>command</i></dt> 
<dd>Specifies a shell command to be executed to list the contents of mailbox <b>file</b>. The specified string value is used as the argument to a <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) call and may therefore contain I/O redirection. The command's stdout is used to generate the window. Internally, the command is generated as</dd>
</dl> <pre>sprintf(buf, scanCommand, file, columns, rows)
</pre> <dl> 
 
<dd>so a %s, %d and %d respectively in <b>scanCommand</b> will generate the values of <b>file</b>, <b>columns</b>, and <b>rows</b>. The default <b>scanCommand</b>, specified by the <i>XLbiff</i> application resources file, is</dd>
</dl> <pre>mailbox-preview %s --width %d --max-messages %d 2&gt;&amp;1
</pre> <dl> 
 
<dd>If a <b>scanCommand</b> is used to change the way the mailbox is accessed (as opposed to change the way the content is displayed), you will need to supply a compatible <b>checkCommand</b>.</dd>
</dl>
<dl> 
<dt><b>-checkCommand</b> <i>command</i></dt> 
<dd>Specifies a shell command to be executed to check for new mail (or some other condition) rather than simply examining the size of the mail file. The specified string value is used as the argument to a <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) call, and the output generated is important. Like <b>xbiff</b>, an exit status of</dd>
<dd>• 0 indicates that a change in condition demands a new evaluation of scanCommand and subsequent popup,</dd> 
 
<dd>• 1 indicates no change in status, and</dd> 
 
<dd>• 2 indicates that the condition has been cleared and the <b>xlbiff</b> window should pop down.</dd><dd>The default, specified by the <i>XLbiff</i> application resources file, is</dd></dl> <pre>mailbox-preview %s --check %d
</pre> <dl> 
 
<dd>Similarly to scanCommand, the checkCommand is generated internally as</dd>
</dl> <pre>sprintf(buf, checkCommand, file, previous)
</pre> <dl> 
 
<dd><b>previous</b> is the numeric value output by the last time checkCommand was run, or zero the first time. This is useful for allowing the checkCommand to maintain state.</dd> 
 
<dd>See the EXAMPLES section, below, for different ways to use checkCommand.</dd>
</dl>
<dl> 
<dt><b>-volume</b> <i>percentage</i></dt> 
<dd>This option specifies how loud the bell should be beeped when new mail comes in.</dd>
</dl>
<p>The following standard X Toolkit command line arguments are commonly used with <b>xlbiff</b>:</p>
<dl> 
<dt><b>-display</b> <i>display</i></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-geometry</b> <i>+x+y</i></dt> 
<dd>This option specifies the preferred position of the scan window.</dd> 
<dt><b>-bg</b> <i>color</i></dt> 
<dd>This option specifies the color to use for the background of the window.</dd> 
<dt><b>-fg</b> <i>color</i></dt> 
<dd>This option specifies the color to use for the foreground of the window.</dd> 
<dt><b>-xrm</b> <i>resourcestring</i></dt> 
<dd>This option specifies a resource string to be used. This is especially useful for setting resources that do not have separate command line options.</dd> 
<dt><b>-help</b></dt> 
<dd>This option indicates that a brief summary of the allowed options should be printed on standard output.</dd>
</dl> <h2>RESOURCES</h2>
<p>The application class name is XLbiff. It understands all of the core resource names and classes as well as:</p>
<dl> 
<dt><b>bottom</b> (class <b>Bottom</b>)</dt> 
<dd>Same as the <b>-bottom</b> option.</dd> 
<dt><b>file</b> (class <b>File</b>)</dt> 
<dd>Same as the <b>-file</b> option.</dd> 
<dt><b>mailerCommand</b> (class <b>MailerCommand</b>)</dt> 
<dd>Same as the <b>-mailerCommand</b> option.</dd> 
<dt><b>scanCommand</b> (class <b>ScanCommand</b>)</dt> 
<dd>Same as the <b>-scanCommand</b> option.</dd> 
<dt><b>checkCommand</b> (class <b>CheckCommand</b>)</dt> 
<dd>Same as the <b>-checkCommand</b> option.</dd> 
<dt><b>resetSaver</b> (class <b>ResetSaver</b>)</dt> 
<dd>Same as the <b>-resetSaver</b> option.</dd> 
<dt><b>update</b> (class <b>Interval</b>)</dt> 
<dd>Same as the <b>-update</b> option.</dd> 
<dt><b>fade</b> (class <b>Fade</b>)</dt> 
<dd>Same as the <b>-fade</b> option.</dd> 
<dt><b>columns</b> (class <b>Columns</b>)</dt> 
<dd>Same as the <b>-columns</b> option.</dd> 
<dt><b>rows</b> (class <b>Rows</b>)</dt> 
<dd>Specifies the maximum height, in lines, of the <i>xlbiff</i> window. The default is 20.</dd> 
<dt><b>led</b> (class <b>Led</b>)</dt> 
<dd>Same as the <b>-led</b> option.</dd> 
<dt><b>ledPopdown</b> (class <b>LedPopdown</b>)</dt> 
<dd>Same as the <b>-ledPopdown</b> option.</dd> 
<dt><b>refresh</b> (class <b>Refresh</b>)</dt> 
<dd>Same as the <b>-refresh</b> option.</dd> 
<dt><b>sound</b> (class <b>Sound</b>)</dt> 
<dd>Specify a command to be run in place of a bell when new mail arrives. For example, on a Sun Sparc you might use:</dd>
<dd> <pre>*sound: /usr/demo/SOUND/play -v %d /usr/demo/SOUND/sounds/doorbell.au</pre> </dd> 
 
<dd>The command is generated internally with <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), so the characters “%d” will be replaced with the numeric value of the <b>volume</b> resource.</dd></dl>
<dl> 
<dt><b>volume</b> (class <b>Volume</b>)</dt> 
<dd>Same as the <b>-volume</b> option.</dd>
</dl> <h2>ACTIONS</h2>
<p><b>xlbiff</b> provides the following actions for use in event translations:</p>
<dl> 
<dt><b>popdown()</b></dt> 
<dd>This action causes the window to vanish.</dd> 
<dt><b>mailer()</b></dt> 
<dd>This action causes <b>xlbiff</b> to pop down the main window and run the defined <b>mailerCommand</b> (if any), waiting for it to exit. Then <b>xlbiff</b> will check for new mail, and if necessary pop up again.</dd> 
<dt><b>exit()</b></dt> 
<dd>This action causes <b>xlbiff</b> to exit.</dd>
</dl>
<p>The default translations are</p>
 <pre>&lt;Button1Press&gt;:  popdown()
&lt;Button2Press&gt;:  mailer()
&lt;Button3Press&gt;:  exit()
</pre> <h2>CUSTOMIZING</h2>
<p>You may want to tweak some values in an app-defaults file and/or add some resources to your .Xdefaults or .Xresources file. See the system app-defaults file <i>/etc/X11/app-defaults/XLbiff</i> for examples of what you can customize.</p>
<p>You also probably want to tell your window manager not to put borders or titlebars or whatever around the <b>xlbiff</b> window.</p>
<p>Note that an MH format file, <i>xlbiff.form</i>, is included. This form</p>
<dl> 
 
<dd>• omits message number, which is meaningless in this context</dd> 
 
<dd>• omits message size, since <i>scan -file</i> can't figure it out</dd> 
 
<dd>• puts a “*” next to the message if your name is on the To: list (to distinguish from mailing lists and cc's)</dd> 
 
<dd>• displays the date in a friendly format</dd> 
 
<dd>• packs as much subject and body into one line as possible.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Bulk maildrops</h3>
<p><b>xlbiff</b> ships with two sample scripts, <i>Bcheck</i> and <i>Bscan</i>, intended to be used in conjunction. These are for checking mail in “bulk” maildrops. See <i>README.bulk</i> for more info.</p> <h3>Laptop fan speed</h3>
<p><b>xlbiff</b> can be used to display your laptop's temperature sensors only when the fan is running. This example uses the <b><a href="/docs/linux/man/1-sensors/">sensors</a></b>(1) program as a scanCommand to display the sensor values. To pop up the info only when the laptop is hot, we can use a check command that extracts from the sensors output whether the fan is running and whether its speed has changed. Here is a possible check script:</p>
 <pre>fan1_speed=$(sensors | sed -E -n '/^fan/{s/.* ([0-9]+).*/\1/p;q}')
echo &quot;$fan1_speed&quot;
[ &quot;$fan1_speed&quot; = 0 ] &amp;&amp; exit 2
[ &quot;$fan1_speed&quot; = &quot;$1&quot; ] &amp;&amp; exit 1
exit 0
</pre> <p>If the script is called <i>xlbiff-fan-check.sh</i>, you can use it by running xlbiff like this:</p>
 <pre>xlbiff -checkCommand 'xlbiff-fan-check.sh %d' -scanCommand sensors
</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>is used to get the default host and display number.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/mail/$USER</i></dt> 
<dd>Default mail file to check.</dd> 
<dt><i>/etc/X11/app-defaults/XLbiff</i></dt> 
<dd>System app-defaults file for X11 resources. Override entries here in your own app-defaults file or your own <i>~/.Xdefaults</i> or <i>~/.Xresources</i> file.</dd> 
<dt><i>~/.netrc</i></dt> 
<dd>Login info for the IMAP server. See <b>mailbox-preview</b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mailbox-preview</b>(1), <b><a href="/docs/linux/man/1-scan/">scan</a></b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7)</p> <h2>BUGS</h2>
<p>Specifying dimensions in <b>-geometry</b> causes badness.</p>
<p>The <b>led</b> option does not work on Suns before SunOS 4.1/X11R5.</p> <h2>AUTHOR</h2>
<p>Ed Santiago &lt;ed@edsantiago.com&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<p><b>xlbiff</b> took shape around the <b>xgoodbye</b> sample program in the O'Reilly <i>X Toolkit Intrinsics Programming Manual</i>. A lot of code was copied from <b>xbiff</b>, including this man page. Thanks also to Stephen Gildea (gildea@expo.lcs.mit.edu) for the many, many contributions that made <b>xlbiff</b> grow from a midnight hack to a more mature product.</p>
<p>The <i>xlbiff.form</i> file was copied and hacked from Jerry Peek's excellent Nutshell book <i>MH &amp; xmh: Email for Users &amp; Programmers</i>.</p>
