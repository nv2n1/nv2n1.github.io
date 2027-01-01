---
title: "X11::Protocol::Ext::MIT_SCREEN_SAVER(3)"
name: "x11-protocol-ext-mit_screen_saver"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-mit_screen_saver/"
description: "X11::Protocol::Ext::MIT_SCREEN_SAVER – external screen saver support"
---

<p>X11::Protocol::Ext::MIT_SCREEN_SAVER – external screen saver support</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('MIT-SCREEN-SAVER')
   or print "MIT-SCREEN-SAVER extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>The MIT-SCREEN-SAVER extension allows a client screen saver program to draw a screen saver. Any client can listen for screen saver activation too.</p>
<p>A screen saver program registers itself and desired window attributes with MitScreenSaverSetAttributes() and selects saver notify events with MitScreenSaverSelectInput(). There can only be one external saver program at any one time.</p>
<p>See <i>examples/mit-screen-saver-external.pl</i> for a complete screen saver program.</p>
<p>See the core SetScreenSaver() for the usual screen idle timeout, saver cycle period, and the &quot;Blank&quot; or &quot;Internal&quot; builtin saver styles. See the core ForceScreenSaver() to forcibly turn on the screen saver.</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('MIT-SCREEN-SAVER');
</pre>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;MitScreenSaverQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which will be the closest to the client requested version that the server supports. <p>The code in this module supports 1.0. The intention would be to automatically negotiate within init_extension() if/when necessary.</p> </dd> 
<dt>&quot;($state, $window, $til_or_since, $idle, $event_mask, $kind) = $X-&gt;MitScreenSaverQueryInfo ($drawable)&quot;</dt> 
<dd>Return information about the screen saver on the screen of $drawable (an integer XID). <p>$state is an enum string &quot;Off&quot;, &quot;On&quot;, or &quot;Disabled&quot;, per &quot;MitScreenSaverState&quot; below.</p> <p>$window is the screen saver window, or &quot;None&quot;. When this window exists it's an override-redirect child of the root window but it doesn't appear in the QueryTree() children of the root. This window exists when an External saver is activated but might not exist at other times (in which case $window is &quot;None&quot;).</p> <p>$til_or_since is a period in milliseconds. If $state is &quot;Off&quot; then it's how long until the saver will be activated due to idle. If $state is &quot;On&quot; then it's how long in milliseconds since the saver was activated. But see &quot;BUGS&quot; below.</p> <p>$idle is how long in milliseconds the screen has been idle. In the X.org servers this is also available as an &quot;IDLETIME&quot; counter in the SYNC extension (see X11::Protocol::Ext::SYNC).</p> <p>$event_mask is the current client's mask as set by MitScreenSaverSelectInput() below.</p> <p>$kind is an enum string &quot;Blanked&quot;, &quot;Internal&quot; or &quot;External&quot; for how the saver is being done now or how it will be done when next activated, per &quot;MitScreenSaverKind&quot; below.</p> </dd> 
<dt>&quot;$X-&gt;MitScreenSaverSelectInput ($drawable, $event_mask)&quot;</dt> 
<dd>Select &quot;MitScreenSaverNotify&quot; events from the screen of $drawable (an XID). $event_mask has two bits,  <pre>                  bitpos  bitval
    NotifyMask      0      0x01
    CycleMask       1      0x02
    </pre> <p>There's no pack function for these yet, so just give the integer bitvals, for example 0x03 for both.</p> </dd> 
<dt>&quot;$X-&gt;MitScreenSaverSetAttributes ($drawable, $class, $depth, $visual, $x, $y, $width, $height, $border_width, key =&gt; value, ...)&quot;</dt> 
<dd>Setup the screen saver window on the screen of $drawable (an XID). <p>The arguments are the same as the core CreateWindow(), except there's no new XID to create and the parent window is always the root window on the screen of $drawable ($drawable could be the root window already).</p> <p>This setup makes the saver &quot;External&quot; kind on its next activation. If the saver is currently active then it's not changed. The client can listen for &quot;MitScreenSaverNotify&quot; (see &quot;EVENTS&quot; below) to know when the saver is activated. The saver window XID is reported in that Notify and exposures etc can be selected on it at that time to know when to draw, unless perhaps a background pixel or pixmap in this MitScreenSaverSetAttributes() is enough.</p> <p>Only one client at a time can setup a saver window like this. If another has done so then an &quot;Access&quot; error results.</p> </dd> 
<dt>&quot;$X-&gt;MitScreenSaverUnsetAttributes ($drawable)&quot;</dt> 
<dd>Unset the screen saver window. If the client did not set the window then do nothing. <p>This changes the saver from &quot;External&quot; kind back to the server builtin. If the screen saver is currently active then that happens immediately.</p> <p>At client shutdown an Unset is done automatically, unless &quot;RetainPermanent&quot; closedown mode.</p> </dd>
</dl> <h2>EVENTS</h2>
<p>&quot;MitScreenSaverNotify&quot; events are sent to the client when selected by MitScreenSaverSelectInput() above. These events report when the screen saver state changes. The event has the usual fields</p>

<pre>    name             &quot;MitScreenSaverNotify&quot;
    synthetic        true if from a SendEvent
    code             integer opcode
    sequence_number  integer
</pre>
<p>and event-specific fields</p>

<pre>    state         &quot;Off&quot;, &quot;On&quot;, &quot;Cycle&quot;
    time          server timestamp (integer)
    root          root window of affected screen (XID)
    window        the screen saver window (XID)
    kind          &quot;Blanked&quot;, &quot;Internal&quot;, &quot;External&quot;
    forced        integer 0 or 1
</pre>
<p>&quot;state&quot; is &quot;Off&quot; if the saver has turned off or &quot;On&quot; if it turned on. &quot;forced&quot; is 1 if the change was due to a ForceScreenSaver() request rather than user activity/inactivity. On/Off events are selected by NotifyMask to MitScreenSaverSelectInput() above.</p>
<p>&quot;state&quot; is &quot;Cycle&quot; if the saver cycling period has expired, which means it's time to show something different. This is selected by CycleMask to MitScreenSaverSelectInput() above.</p>
<p>&quot;kind&quot; is the current saver kind per &quot;MitScreenSaverKind&quot; below.</p> <h2>ENUM TYPES</h2>
<p>The following types are available for &quot;$X-&gt;interp()&quot; and &quot;$X-&gt;num()&quot; after init_extension().</p>
<dl> 
<dt>MitScreenSaverKind</dt> 
<dd> <pre>    &quot;Blanked&quot;    0     video output turned off
    &quot;Internal&quot;   1     server builtin saver
    &quot;External&quot;   2     external saver client
    </pre> </dd> 
<dt>MitScreenSaverState</dt> 
<dd>The state of the screen saver, as returned by MitScreenSaverQueryInfo() and in &quot;MitScreenSaverNotify&quot; events.  <pre>    &quot;Off&quot;         0
    &quot;On&quot;          1
    &quot;Cycle&quot;       2
    &quot;Disabled&quot;    3
    </pre> </dd>
</dl>
<p>For example,</p>

<pre>    my $num = $X-&gt;num(&quot;MitScreenSaverKind&quot;, &quot;External&quot;);
    # sets $num to 2
</pre> <h2>BUGS</h2>
<p>In XFree86 and X.org servers through to circa X.org 1.10, if the screen saver is activated with a ForceScreenSaver() request then the $til_or_since from MitScreenSaverQueryInfo() is a big number, apparently being a negative for the future time when it would have activated due to idle. There's no attempt to do anything about that here.</p>
<p>Also in these servers when the saver is &quot;On&quot; the idle timeout apparently continues to fire too, so the &quot;since&quot; of $til_or_since is only since the last firing, as if screen saver was re-activated, not the time since first activated, or something like that.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::DPMS</p>
<p><i>/usr/share/doc/x11proto-scrnsaver-dev/saver.txt.gz</i></p>
<p><b><a href="/docs/linux/man/1-xset/">xset</a></b>(1), for setting the core screen saver parameters from the command line.</p>
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xssstate/">xssstate</a></b>(1), <b>xprintidle</b>(1), X11::IdleTime</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2016, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
