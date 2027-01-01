---
title: "X11::Protocol::XSetRoot(3)"
name: "x11-protocol-xsetroot"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-xsetroot/"
description: "X11::Protocol::XSetRoot – set root window background"
---

<p>X11::Protocol::XSetRoot -- set root window background</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol::XSetRoot;
 X11::Protocol::XSetRoot-&gt;set_background (color =&gt; 'green');
 # or given $X, but which then can't be used any more
 X11::Protocol::XSetRoot-&gt;set_background
                  (X       =&gt; $X,
                   pixmap  =&gt; $pixmap_xid,
                   pixmap_allocated_colors =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>This module sets the X root window background in the style of the &quot;xsetroot&quot; program.</p>
<p>The simplest use is a named colour interpreted by the server's usual AllocNamedColor() or a 1 to 4 digit hex string like &quot;#RRGGBB&quot; or &quot;#RRRRGGGGBBBB&quot;.</p>

<pre>    X11::Protocol::XSetRoot-&gt;set_background
                               (color =&gt; 'green');
    X11::Protocol::XSetRoot-&gt;set_background
                               (color =&gt; '#FF0000'); # red
</pre>
<p>A pattern can be set with a pixmap. A pixmap the size of the screen can give a full background picture.</p>

<pre>    # draw $pixmap with say $X-&gt;black_pixel and $X-&gt;white_pixel,
    # then set it with
    X11::Protocol::XSetRoot-&gt;set_background
                               (X      =&gt; $X,
                                pixmap =&gt; $pixmap);
</pre>
<p>set_background() takes ownership of the given $pixmap and frees it with FreePixmap() once put into the window background.</p>
<p>Setting the root to a pixmap drawn by a program is the main use for this module. If you just want a solid colour then that can be done easily enough with the actual &quot;xsetroot&quot; program.</p> <h3>Retained Resources</h3>
<p>Allocated pixel colours (in &quot;PseudoColor&quot; etc) and any &quot;use_esetroot&quot; preserve pixels and the pixmap with &quot;SetCloseDownMode ('RetainPermanent')&quot; and leave root window properties &quot;_XSETROOT_ID&quot; or &quot;ESETROOT_PMAP_ID&quot; ready to released by a KillClient() in a future background change.</p>
<p>In these cases the $X connection cannot be used any more since a further background change and consequent KillClient() could occur at any time, perhaps immediately.</p>
<p>If a &quot;pixmap&quot; is given then if it contains any allocated pixels (AllocColor() etc) then this should be indicated with the &quot;pixmap_allocated_colors&quot; option. (Allocated pixels are noticed automatically for &quot;pixel&quot; and &quot;color&quot; options.)</p>

<pre>    # AllocColor colours, draw $pixmap with them, then
    #
    X11::Protocol::XSetRoot-&gt;set_background
                               (X      =&gt; $X,
                                pixmap =&gt; $pixmap,
                                pixmap_allocated_colors =&gt; 1);
    # don't use $X any more
</pre>
<p>The easiest thing is to close an $X connection immediately after a set_background(). Perhaps there could be a return value to say whether a retain was done and thus the connection cannot be used again. Or perhaps in the future if &quot;X11::Protocol&quot; had an explicit &quot;$X-&gt;close()&quot; then that could be done here so a closed connection would indicate it cannot be used further.</p>
<p>If the root visual is static (&quot;TrueColor&quot; etc) then there's no colour allocation as such (AllocColor() is just a lookup). In this case set_background() knows there's no need for &quot;RetainPermanent&quot; for colours, only for pixmaps.</p>
<p>If the &quot;color&quot; or &quot;pixel&quot; options are the screen &quot;black_pixel&quot; or &quot;white_pixel&quot; then those pixels exist permanently in the root colormap and set_background() knows there's no need to &quot;RetainPermanent&quot; for them. If the server has the TOG-CUP extension (see X11::Protocol::Ext::TOG_CUP) then any permanent pixels there are recognised too.</p> <h2>Virtual Root</h2>
<p>&quot;XSetRoot&quot; looks for &quot;__SWM_VROOT&quot; using X11::Protocol::WM root_to_virtual_root() and acts on that when applicable. Such a virtual root is used by &quot;amiwm&quot;, &quot;swm&quot; and &quot;tvtwm&quot; window managers and the &quot;xscreensaver&quot; program.</p>
<p>The enlightenment window manager, however, uses a background window covering the root window. This stops most root window programs from working, including XSetRoot here.</p> <h2>Esetroot</h2>
<p>The &quot;Esetroot&quot; program and various compatible programs such as &quot;fvwm-root&quot; use a separate set of properties from what &quot;xsetroot&quot; uses. The &quot;Esetroot&quot; method records the root pixmap ready for use by programs such as &quot;Eterm&quot;, eg. to implement pseudo-transparency (its &quot;Eterm --trans&quot;, which the method was designed for).</p>
<p>The set_background() option &quot;use_esetroot&quot; uses the &quot;Esetroot&quot; style rather than the default &quot;xsetroot&quot; style. It can be used with the &quot;pixel&quot; or &quot;color&quot; options too and in that case set_background() makes a 1x1 pixmap to give a solid colour.</p>
<p>set_background() always deletes and kills (as appropriate) both the &quot;xsetroot&quot; and &quot;Esetroot&quot; properties since both are superseded by a new background.</p>
<p>For reference, to use &quot;Eterm --trans&quot; (as of its version 0.9.6 March 2011) an &quot;Esetroot&quot; background should be present when &quot;Eterm&quot; starts and it should not be removed later (and not set to &quot;None&quot;). &quot;Eterm&quot; won't notice an initial &quot;Esetroot&quot; while it's running. This means do an &quot;Esetroot&quot; before running &quot;Eterm&quot; and then do all future background changes in &quot;Esetroot&quot; style.</p>
<p>The advantage of the &quot;Esetroot&quot; method is that the root pixmap is available for client programs to use in creative ways. If the client draws some of the root pixmap as its own background then it can appear semi-transparent. This doesn't require the SHAPE extension and allows visual effects like shading or dithering too.</p>
<p>For comparison, the &quot;xsetroot&quot; style means the root pixmap is not available to client programs. In principle that allows the server to apply it to the hardware and never refer to it again. In practice that might not occur, for example if multiple console &quot;virtual terminals&quot; mean the server must give up the hardware when switched away.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;X11::Protocol::XSetRoot-&gt;set_background (key=&gt;value, ...)&quot;</dt> 
<dd>Set the root window background to a pixmap or colour. The key/value parameters are  <pre>    X        =&gt; X11::Protocol object
    display  =&gt; string &quot;:0.0&quot; etc
    screen   =&gt; integer, eg. 0
    root     =&gt; XID of root window
    color    =&gt; string
    pixel    =&gt; integer pixel value
    pixmap   =&gt; XID of pixmap to display, or &quot;None&quot;
    pixmap_allocated_colors =&gt; boolean, default false
    use_esetroot =&gt; boolean, default false
    </pre> <p>The server is given by an &quot;X&quot; connection object, or a &quot;display&quot; name to connect to, or the default is the &quot;DISPLAY&quot; environment variable.</p> <p>The root window is given by &quot;root&quot; or &quot;screen&quot;, or the default is the default screen in $X either per &quot;$X-&gt;choose_screen()&quot; or the default from the display name.</p> <p>The background to show is given by a colour name, pixel value, or pixmap. &quot;color&quot; can be anything understood by the server AllocNamedColor(), plus 1 to 4 digit hex</p>  <pre>    blue              named colours
    #RGB              hex digits
    #RRGGBB
    #RRRGGGBBB
    #RRRRGGGGBBBB
    </pre> <p>&quot;pixel&quot; is an integer pixel value in the root window colormap. It's automatically recognised as allocated or not (the screen pre-defined black or white and TOG-CUP reserved pixels are permanent and so reckoned not allocated).</p> <p>&quot;pixmap&quot; is an XID integer. set_background() takes ownership of this pixmap and will FreePixmap() once installed. &quot;None&quot; or 0 means no pixmap, which gives the server's default root background (usually a black and white weave pattern).</p> <p>&quot;pixmap_allocated_colors&quot; should be true if any of the pixels in &quot;pixmap&quot; were allocated with AllocColor() etc, as opposed to just the screen pre-defined black and white pixels (and any TOG-CUP permanent pixels).</p> <p>&quot;use_esetroot&quot; means use the root window properties in the style of &quot;Esetroot&quot;. This allows programs such as &quot;Eterm&quot; to use the root background for &quot;pseudo-transparency&quot; or in other creative ways.</p> <p>When an allocated pixel or a pixmap with allocated pixels is set as the background the &quot;_XSETROOT_ID&quot; mechanism described above means the $X connection could be killed by another &quot;xsetroot&quot; at any time, perhaps immediately, and for that reason $X should not be used any more. The easiest way is to make set_background() the last thing done on $X.</p> <p>Setting an allocated &quot;pixel&quot; or any &quot;pixmap&quot; can only be done on a $X connection as such, not with the &quot;display&quot; option. This is because retaining the colours with the &quot;_XSETROOT_ID&quot; mechanism can only be done from the client connection which created the resources, not a new separate client connection.</p> </dd>
</dl> <h2>ROOT WINDOW PROPERTIES</h2>
<dl> 
<dt>&quot;_XSETROOT_ID&quot;</dt> 
<dd>For &quot;xsetroot&quot;, if colours in the root window background are allocated by AllocColor() etc then &quot;_XSETROOT_ID&quot; is a pixmap XID which can be killed by KillClient() to free those colours when the root background is replaced. &quot;_XSETROOT_ID&quot; is only a 1x1 dummy pixmap, it's not the actual root background pixmap.</dd> 
<dt>&quot;_XROOTPMAP_ID&quot;</dt> 
<dd>For &quot;Esetroot&quot; style, this is the current root window background pixmap. It might be set by an &quot;Esetroot&quot; which has run and exited, or it might be set by a window manager or similar which is still running. <p>Client programs can use this to combine the root background into their own window in interesting ways. Listen to &quot;PropertyNotify&quot; on the root window for changes to &quot;_XROOTPMAP_ID&quot;. Note that this pixmap belongs to another client so it could be freed at any time. Protocol errors when copying or drawing from it should generally be ignored, or cause a fallback to some default.</p> </dd> 
<dt>&quot;ESETROOT_PMAP_ID&quot;</dt> 
<dd>For &quot;Esetroot&quot; style, this is the same as &quot;_XROOTPMAP_ID&quot; if that pixmap was created by &quot;Esetroot&quot; and saved by SetCloseDownMode('RetainPermanent'). This should be freed by KillClient() if the background is replaced. <p>The specification &lt;http://www.eterm.org/docs/view.php?doc=ref#trans&gt; advises killing &quot;ESETROOT_PMAP_ID&quot; only when equal to &quot;_XROOTPMAP_ID&quot;. Probably it's safer to always kill &quot;ESETROOT_PMAP_ID&quot; if replacing its value, to be sure of not leaking resources. But perhaps if both &quot;ESETROOT_PMAP_ID&quot; and &quot;_XROOTPMAP_ID&quot; exist then they are always equal.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;DISPLAY&quot;</dt> 
<dd>The default X server.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/X11/rgb.txt</i> on the server, being the usual colour names database for the &quot;color&quot; option above.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::TOG_CUP</p>
<p><b><a href="/docs/linux/man/1-xsetroot/">xsetroot</a></b>(1), <b><a href="/docs/linux/man/1-esetroot/">Esetroot</a></b>(1), <b><a href="/docs/linux/man/1-eterm/">Eterm</a></b>(1), <b><a href="/docs/linux/man/1-fvwm-root/">fvwm-root</a></b>(1)</p>
<p>&lt;http://www.eterm.org/docs/view.php?doc=ref#trans&gt; &lt;http://www.eterm.org/doc/Eterm_reference.html#trans&gt; &lt;file:///usr/share/doc/eterm/Eterm_reference.html#trans&gt;</p>
<p>See <i>examples/view-root.pl</i> for a simple program to display the root window contents.</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
