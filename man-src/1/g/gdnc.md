---

title: "gdnc(1)"
name: "gdnc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdnc/"
description: "gdnc – GNUstep Distributed Notification Center"
---

<p>gdnc – GNUstep Distributed Notification Center</p> <h2>SYNOPSIS</h2>
<pre><code>gdnc</code></pre><h2>DESCRIPTION</h2>
<p>The gdnc daemon is used by GNUstep programs to send notifications and messages to one another. By default it uses private inter-process communications accessible only to the curtrent user on the machine on which it is running (where the operating system supports them).</p>
<p>Every user needs to have his own instance of <b>gdnc</b> running. While <b>gdnc</b> will be started automatically as soon as it is needed, it is recommended to start <b>gdnc</b> in a personal login script like ~/.bashrc or ~/.cshrc. Alternatively (if you have no command-line tools which use distributed notifications) you can launch gdnc when your windowing system or the window manager is started. For example, on systems with X11 you can launch <b>gdnc</b> from your .xinitrc script or alternatively - if you are running Window Maker - put it in Window Maker's autostart script. See the <i>GNUstep Build Guide</i> for a sample startup script.</p> <h2>OPTIONS</h2>
<p>To attach <b>gdnc</b> to a remote session use the</p>
<dl> 
<dt><b>-NSHost </b><i>hostname</i></dt> 
<dd>argument.</dd>
</dl>
<p>To run a copy of the server to handle public notifications (available to all users on the local machine)</p>
<dl> 
<dt><b>-GSPublic YES</b></dt> 

</dl>
<p>To run a copy of the server to handle network-public notifications (available to all users able to connect to the local machine on the network)</p>
<dl> 
<dt><b>-GSNetwork YES</b></dt> 

</dl> <h2>DIAGNOSTICS</h2>
<p><b>gdomap -L GDNCServer</b> will lookup instances of gdnc which were launched with the NSHost, GSPublic, or GSNetwork command line arguments.</p>
<p>Alternatively, <b>gdomap -N</b> will list all registered names on the local host.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-gdomap/">gdomap</a>(8), <a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7), gpbs(1)</p>
<p><i>The GNUstep Build Guide</i> example startup script: &lt;http://gnustep.made-it.com/BuildGuide/index.html#GNUSTEP.SERVICES&gt;</p> <h2>HISTORY</h2>
<p>Work on <b>gdnc</b> started October 1998.</p>
<p>This manual page first appeared in gnustep-base 1.7.2 (July 2003).</p> <h2>AUTHORS</h2>
<p><b>gdnc</b> was written by Richard Frith-Macdonald &lt;rfm@gnu.org&gt;.</p>
<p>This man page was written by Martin Brecher &lt;martin@mb-itconsulting.com&gt;.</p>
