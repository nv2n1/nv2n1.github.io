---
title: "X11::Protocol::Ext::DAMAGE(3)"
name: "x11-protocol-ext-damage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-damage/"
description: "X11::Protocol::Ext::DAMAGE – drawing notifications"
---

<p>X11::Protocol::Ext::DAMAGE – drawing notifications</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('DAMAGE')
   or print "DAMAGE extension not available";
 my $damage = $X-&gt;new_rsrc;
 $X-&gt;DamageCreate ($damage, $drawable, 'NonEmpty');
 sub my_event_handler {
   my %h = @_;
   if ($h{'name'} eq 'DamageNotify') {
     my $drawable = $h{'drawable'};
     $X-&gt;DamageSubtract ($damage, 'None', $parts_region);
     # do something for $parts_region changed in $drawable
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>The DAMAGE extension lets a client listen for changes to drawables (windows, pixmaps, etc) due to drawing operations, including drawing into sub-windows which appears in the parent.</p>
<p>This can be used for various kinds of efficient copying or replicating of window contents, such as cloning to another screen, showing a magnified view, etc. The root window can be monitored to get changes on the whole screen.</p>
<p>Content changes due to drawing are conceived as &quot;damage&quot;. A server-side damage object accumulates areas as rectangles to make a server-side &quot;region&quot; per the XFIXES 2.0 extension (see X11::Protocol::Ext::XFIXES)</p>
<p>A DamageNotify event is sent from a damage object. A reporting level controls the level of detail, ranging from just one event on becoming non-empty, up to an event for every drawing operation affecting the relevant drawable.</p>
<p>Fetching an accumulated damage region (or part of it) is reckoned as a &quot;repair&quot;. It doesn't change any drawables in any way, just fetches the region from the damage object. This fetch is atomic, so nothing is lost if the listening client is a bit lagged etc.</p>
<p>See <i>examples/damage-duplicate.pl</i> for one way to use damage to duplicate a window in real-time.</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension(), as per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $is_available = $X-&gt;init_extension('DAMAGE');
</pre> <h3>DAMAGE 1.0</h3>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;DamageQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be less than requested (but not more). <p>The current code supports up to 1.1. If asking for higher then be careful that it's upwardly compatible. The module code negotiates a version in init_extension() so explicit DamageQueryVersion() is normally not needed.</p> </dd> 
<dt>&quot;$X-&gt;DamageCreate ($damage, $drawable, $level)&quot;</dt> 
<dd>Create a new damage object in $damage (a new XID) which monitors changes to $drawable. If $drawable is a window then changes to its subwindows are included too.  <pre>    # listening to every change on the whole screen
    my $damage = $X-&gt;new_rsrc;
    $X-&gt;DamageCreate ($damage, $X-&gt;root, 'RawRectangles');
    </pre> <p>$level is an enum string controlling how often &quot;DamageNotify&quot; events are emitted (see &quot;EVENTS&quot; below).</p>  <pre>    RawRectangles      every change
    DeltaRectangles    when damage region expands
    BoundingBox        when damage bounding box expands
    NonEmpty           when damage first becomes non-empty
    </pre> </dd> 
<dt>&quot;$X-&gt;DamageDestroy ($damage)&quot;</dt> 
<dd>Destroy $damage.</dd> 
<dt>&quot;$X-&gt;DamageSubtract ($damage, $repair_region, $parts_region)&quot;</dt> 
<dd>Move the accumulated region in $damage to $parts_region (a region XID), and clear it from $damage. <p>If $parts_region is &quot;None&quot; then $damage is cleared and the region discarded. This can be used if for example the entire $drawable will be copied or re-examined, so the exact parts are not needed.</p> <p>$repair_region is what portion of $damage to consider. &quot;None&quot; means move and clear everything in $damage. Otherwise $repair_region is a region XID and the portion of the damage region within $repair_region is moved and cleared. Anything outside is left in $damage.</p> <p>If anything is left in $damage then a new &quot;DamageNotify&quot; event is immediately sent. This can be good for instance if you picked out a $repair_region corresponding to what you thought was the window size (perhaps from the &quot;geometry&quot; field of a &quot;DamageNotify&quot; event), but it has grown in the interim.</p> <p>Region objects here can be created with the XFIXES 2.0 extension (see X11::Protocol::Ext::XFIXES). It should be available whenever DAMAGE is available. If using &quot;None&quot; and &quot;None&quot; to clear and discard then region objects are not required and there's no need for an init_extension('XFIXES').</p> </dd>
</dl> <h3>DAMAGE 1.1</h3>
<dl> 
<dt>&quot;$X-&gt;DamageAdd ($drawable, $region)&quot;</dt> 
<dd>Report to any interested damage objects that changes have occurred in $region (a region XID) of $drawable. <p>This is used by clients which modify a drawable in ways not seen by the normal protocol drawing operations. For example an MIT-SHM shared memory pixmap modified by writing to the memory (see X11::Protocol::Ext::MIT_SHM), or the various &quot;direct rendering&quot; to graphics hardware or GL etc.</p> </dd>
</dl> <h2>EVENTS</h2>
<p>&quot;DamageNotify&quot; events are sent to the client which created the damage object. These events are always generated, there's nothing to select or deselect them. The event has the usual fields</p>

<pre>    name             &quot;DamageNotify&quot;
    synthetic        true if from a SendEvent
    code             integer opcode
    sequence_number  integer
</pre>
<p>and event-specific fields</p>

<pre>    damage        XID, damage object
    drawable      XID, as from DamageCreate
    level         enum, as from DamageCreate
    more          boolean, if more DamageNotify on the way
    time          integer, server timestamp
    area          arrayref [$x,$y,$width,$height]
    geometry      arrayref [$rootx,$rooty,$width,$height]
</pre>
<p>&quot;drawable&quot; and &quot;level&quot; are as from the DamageCreate() which made the &quot;damage&quot; object.</p>
<p>&quot;more&quot; is true if there's further &quot;DamageNotify&quot; events on the way for this damage object. This can happen when the &quot;level&quot; means there's a set of &quot;area&quot; rectangles to report.</p>
<p>&quot;area&quot; is a rectangle within &quot;drawable&quot;, as a 4-element arrayref,</p>

<pre>    [ $x, $y, $width, $height ]
</pre>
<p>What it covers depends on the reporting level requested,</p>
<ul> <li>&quot;RawRectangles&quot; -- a rectangle around an arc, line, etc, drawing operation which changed &quot;drawable&quot;.</li> <li>&quot;DeltaRectangles&quot; -- an additional rectangle extending the damage region. Only new rectangles are reported, not any of the existing damage region. Reporting a region addition may require multiple &quot;DamageNotify&quot; events.</li> <li>&quot;BoundingBox&quot; -- a bounding box around the damage region accumulated, bigger than previously reported.</li> <li>&quot;NonEmpty&quot; -- umm, something, maybe the entire drawable.</li>
</ul>
<p>&quot;geometry&quot; is the current size and position of the drawable as a 4-element arrayref in root window coordinates. For a pixmap $root_x and $root_y are 0.</p>

<pre>    [ $root_x, $root_y, $width, $height ]
</pre> <h2>ENUM TYPES</h2>
<p>The reporting level above is type &quot;DamageReportLevel&quot;. So for example (after a successful &quot;$X-&gt;init_extension('DAMAGE')&quot;),</p>

<pre>    $number = $X-&gt;num('DamageReportLevel', 'RawRectangles');
    $string = $X-&gt;interp('DamageReportLevel', 3);
</pre>
<p>See &quot;SYMBOLIC CONSTANTS&quot; in X11::Protocol.</p> <h2>ERRORS</h2>
<p>Error type &quot;Damage&quot; is a bad $damage resource XID in a request.</p> <h2>BUGS</h2>
<p>The server extension version number is queried in the init_extension(), but not yet made available as such. The version determines whether DamageAdd() ought to work. Currently that request is always setup, but presumably generates an Opcode error if the server doesn't have it.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::XFIXES</p>
<p><i>/usr/share/doc/x11proto-damage-dev/damageproto.txt.gz</i>, &lt;http://cgit.freedesktop.org/xorg/proto/damageproto/tree/damageproto.txt&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
