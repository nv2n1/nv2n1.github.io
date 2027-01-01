---
title: "gpbs(1)"
name: "gpbs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpbs/"
description: "gpbs – GNUstep PasteBoard Server"
---

<p>gpbs – GNUstep PasteBoard Server</p> <h2>SYNOPSIS</h2>
<pre><code>gpbs</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpbs</b> daemon serves as a clipboard/pasteboard for GNUstep programs, handling the copying, cutting and pasting of objects as well as drag and drop operations between applications.</p>
<p>Every user needs to have his own instance of <b>gpbs</b> <br/> running. While <b>gpbs</b> will be started automatically as soon as it is needed, it is recommend to start <b>gpbs</b> in a personal login script like ~/.bashrc or ~/.cshrc. Alternatively you can launch gpbs when your windowing system or the window manager is started. For example, on systems with X11 you can launch <b>gpbs</b> from your .xinitrc script or alternatively - if you are running Window Maker - put it in Window Maker's autostart script. See the <i>GNUstep Build Guide</i> for a sample startup script.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-NSHost</b> <b>&lt;hostname&gt;</b></dt> 
<dd>attaches <b>gpbs</b> to a remote session.  </dd> 
<dt><b>--GSStartupNotification</b></dt> 
<dd>sends a notification through the NSDistributedNotificationCenter (i.e. gdnc) so that apps know that it has started up. This is only relevant if the application itself tries to startup <b>gpbs</b> (which means <b>gpbs</b> was not started at session login).</dd> 
<dt><b>--daemon</b></dt> 
<dd>starts <b>gpbs</b> as a daemon - mostly this means that all output gets sent to syslog rather than the terminal.</dd> 
<dt><b>--no-fork</b></dt> 
<dd>does not fork a separate process</dd> 
<dt><b>--verbose</b></dt> 
<dd>makes <b>bs</b> his logging more verbose  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>gdomap -L GNUstepGSPasteboardServer</b> will lookup instances of <b>gpbs.</b></p>
<p>Alternatively, <b>gdomap -N</b> will list all registered names on the local host.</p> <h2>BUGS</h2>
<p>Versions of <b>gpbs</b> up to (including) 1.7.2 have problems with copy and paste of mulit-lingual text, as it used the atom XA_STRING alone to exchange string data between X clients (and thus GNUstep clients). This means <b>gpbs</b> is inherently unable to do cut-and-paste with characters other than ISO Latin1 ones, TAB, and NEWLINE.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gdnc/">gdnc</a>(1), <a href="/docs/linux/man/8-gdomap/">gdomap</a>(8), <a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7) <a href="/docs/linux/man/1-xinit/">xinit</a>(1) wmaker(1)</p>
<p><i>The GNUstep Build Guide</i> example startup script: &lt;http://gnustep.made-it.com/BuildGuide/index.html#GNUSTEP.SERVICES&gt;</p> <h2>HISTORY</h2>
<p>Work on <b>gdnc</b> started August 1997.</p>
<p>This manual page first appeared in gnustep-back 0.8.8 (July 2003).</p> <h2>AUTHORS</h2>
<p>gpbs was written by Richard Frith-McDonald &lt;rfm@gnu.org&gt;</p>
<p>This man page was written by Martin Brecher &lt;martin@mb-itconsulting.com&gt; with contributions from Kazunobu Kuriyama &lt;kazunobu.kuriyama@nifty.com&gt;.</p>
<p>This man page was updated September 2006 by Dennis Leeuw (dleeuw@made-it.com) with notes by Adam Fedor (fedor@doc.com).</p>
