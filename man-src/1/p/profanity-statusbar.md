---
title: "profanity-statusbar(1)"
name: "profanity-statusbar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-statusbar/"
description: "/statusbar – the Profanity /statusbar command."
---

<p>/statusbar – the Profanity /statusbar command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage statusbar display preferences.</p>
 <h2>SYNOPSIS</h2>
<p>/statusbar show name|number|read</p><p>/statusbar hide name|number|read</p><p>/statusbar maxtabs &lt;value&gt;</p><p>/statusbar tablen &lt;value&gt;</p><p>/statusbar tabmode default|dynamic|actlist</p><p>/statusbar self user|barejid|fulljid|off</p><p>/statusbar chat user|jid</p><p>/statusbar room title bookmark|jid|localpart|name</p><p>/statusbar up</p><p>/statusbar down</p><h2>ARGUMENTS</h2>
<p><b>maxtabs &lt;value&gt;</b></p>
<p>Set the maximum number of tabs to display, &lt;value&gt; must be between 0 and 10.</p>
<p><b>tablen &lt;value&gt;</b></p>
<p>Set the maximum number of characters to show as the tab name, 0 sets to unlimited.</p>
<p><b>tabmode default|dynamic|actlist</b></p>
<p>Set the mode tabs are shown. `dynamic` is a mode that displays tabs conveniently around current tab, thus providing proper pagination. `actlist` setting shows only active tabs. `default` setting always shows tabs in 1 to max_tabs range.</p>
<p><b>show|hide name</b></p>
<p>Show or hide names in tabs.</p>
<p><b>show|hide number</b></p>
<p>Show or hide numbers in tabs.</p>
<p><b>show|hide read</b></p>
<p>Show or hide inactive tabs.</p>
<p><b>self user|barejid|fulljid</b></p>
<p>Show account user name, barejid, fulljid as status bar title.</p>
<p><b>self off</b></p>
<p>Disable showing self as status bar title.</p>
<p><b>chat user|jid</b></p>
<p>Show users name, or fulljid. Change needs a redraw/restart to take effect.</p>
<p><b>room title bookmark|jid|localpart|name</b></p>
<p>Display the bookmark name, JID, JID localpart, or room name as the title for MUC tabs.</p>
<p><b>up</b></p>
<p>Move the status bar up the screen.</p>
<p><b>down</b></p>
<p>Move the status bar down the screen.</p>
 <h2>EXAMPLES</h2>
<p>/statusbar maxtabs 8</p>

<p>/statusbar tablen 5</p>

<p>/statusbar tabmode actlist</p>

<p>/statusbar self user</p>

<p>/statusbar chat jid</p>

<p>/statusbar hide read</p>

<p>/statusbar hide name</p>
