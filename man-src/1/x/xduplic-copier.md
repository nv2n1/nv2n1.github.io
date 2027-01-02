---
title: "xduplic-copier(1)"
name: "xduplic-copier"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xduplic-copier/"
description: "xduplic-copier – type into multiple X windows at once"
---

<p>xduplic-copier – type into multiple X windows at once</p> <h2>SYNOPSIS</h2>
<pre><code>xduplic-copier</code></pre><h2>DESCRIPTION</h2>
<p>xduplic-copier lets you type into multiple X windows at once.</p>
<p>It has a very basic user interface for selecting which windows to type into.</p> <h2>OPTIONS</h2>
<p>xduplic-copier ignores its command-line arguments.</p> <h2>MODES</h2>
<p>xduplic-copier puts up a small window with some text in it. It has two modes:</p>
<dl> 
<dt>Idle: &quot;<b>i 0</b>&quot; (red); Typing &quot;<b>T</b> <i>count</i>&quot; (green)</dt> 
<dd>If you type keystrokes into xduplic-copier, they will be replicated to all the selected windows (if there are any). (You can also type into the selected windows individually in the normal way.) count is the number of selected windows. The starting mode is Idle; you should left-click to start selecting.</dd> 
<dt>Selecting: &quot;<b>S</b> <i>count</i>&quot; (white)</dt> 
<dd>In this mode xduplic-copier has grabbed the mouse pointer and you can indicate which windows you are going to want to type into.</dd>
</dl> <h2>MOUSE ACTIONS</h2>
<dl> 
<dt>Left-click in xduplic-copier</dt> 
<dd>Switch between typing and selecting modes.</dd> 
<dt>Right-click in xduplic-copier</dt> 
<dd>Quit.</dd> 
<dt>Left-click in another window while selecting</dt> 
<dd>Select this window. (Beeps if already selected.)</dd> 
<dt>Right-click in another window while selecting</dt> 
<dd>Deselect this window. (Beeps if not selected.)</dd> 
<dt>Right-click in root window (ie, desktop background) while selecting</dt> 
<dd>Deselect all windows.</dd> 
<dt>Q key while selecting</dt> 
<dd>Quits.</dd>
</dl> <h2>XTERM AND ALLOW SENDEVENTS</h2>
<p>xduplic-copier does its work by generating synthetic events for the selected windows, using XSendEvent. Unfortunately the xterm authors think that allowing XSendEvent is a security problem; they are wrong: any untrusted person can already take over your xterms anyway. But the xterm authors have configured xterm to discard synthetic events by default.</p>
<p>You can solve this at runtime by bringing up the ctrl-leftbutton menu in each xterm, and ticking the option &quot;Allow SendEvents&quot;. Or you can set the allowSendEvents in your xterm X resources.</p>
<p>Neither of these significantly reduce your security. Indeed, xterm itself allows these properties to be set via the X toolkit system's remote widget property setting arrangements - so it would be possible for xduplic-copier to set this property itself on any xterms it encountered. Unfortunately doing so would be a lot of tedious programming.</p> <h2>BUGS</h2>
<p>If one of the windows you have selected is closed, and you try typing, xduplic-copier will crash due to an unhandled X11 error. If you notice that you have got into this state, you cannot retain your set of selected windows because there is no way to click on the now-destroyed window to deselect it. You can keep xduplic-copier from crashing by right-clicking on the background in selecting mode, and then reselecting all your windows, which may be marginally more convenient than restarting it.</p>
<p>The UI is perhaps excessively sparse.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Ian Jackson &lt;ijackson@chiark.greenend.org.uk&gt; wrote xduplic-copier some time in 2002, and updated it in 2013. The manpage is from 2013.</p>
<p>xduplic-copier is govered by the GNU GPL, v3 or later.</p>
