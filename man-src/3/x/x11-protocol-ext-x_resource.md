---
title: "X11::Protocol::Ext::X_Resource(3)"
name: "x11-protocol-ext-x_resource"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-x_resource/"
description: "X11::Protocol::Ext::X_Resource – server resource usage"
---

<p>X11::Protocol::Ext::X_Resource – server resource usage</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('X-Resource')
   or print "X-Resource extension not available";
 my @clients = $X-&gt;XResourceQueryClients();
 my %resources = $X-&gt;XResourceQueryClientResources ($client_xid);
 my $bytes = $X-&gt;XResourceQueryClientPixmapBytes ($client_xid);</code></pre><h2>DESCRIPTION</h2>
<p>The X-Resource extension gives some server resource utilization information, mainly for use as diagnostics.</p>
<ul> <li>Current client connections and their XID ranges.</li> <li>How many windows, pixmaps, GCs, etc in use by a given client.</li> <li>Total memory used by all the pixmaps of a given client.</li>
</ul>
<p>&quot;Resources&quot; here means memory, objects, etc, not to be confused with the resource database of user preferences and widget settings of &quot;RESOURCES&quot; in <a href="/docs/linux/man/7-x/">X</a>(7).</p>
<p>See <i>examples/xresource-print.pl</i> for a simple dump of the resources reported.</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension(), as per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $is_available = $X-&gt;init_extension('X-Resource');
</pre>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;XResourceQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate the extension version. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be lower than requested (but not higher). <p>The current code supports X-Resource 1.0. The intention is for this module to automatically negotiate in &quot;$X-&gt;init_extension()&quot; if/when needed.</p> </dd> 
<dt>&quot;@clients = $X-&gt;XResourceQueryClients ()&quot;</dt> 
<dd>Return a list of client connections on the server. Each returned value is an arrayref pair  <pre>    [ $xid_base, $xid_mask ]
    </pre> <p>$xid_base (an integer) is the start of XIDs for the client.</p> <p>$xid_mask (an integer) is a bit mask for the XIDs above that base which the client may use. For example $xid_base might be 0xA00000 and $xid_mask 0x1FFFFF, meaning 0xA00000 through 0xBFFFFF is this client.</p>  <pre>    my @clients = $X-&gt;XResourceQueryClients;
    print &quot;there are &quot;,scalar(@clients),&quot; clients\n&quot;;
    foreach my $aref (@clients) {
      my $xid_base = $aref-&gt;[0];
      my $xid_mask = $aref-&gt;[1];
      printf &quot;client base %X mask %X\n&quot;, $xid_base, $xid_mask;
    }
    </pre> <p>The given $X connection itself is included in the return. Its base and mask are per &quot;$X-&gt;{'resource_id_base'}&quot; and &quot;$X-&gt;{'resource_id_mask'}&quot;.</p> </dd> 
<dt>&quot;($atom,$count,...) = $X-&gt;XResourceQueryClientResources ($xid)&quot;</dt> 
<dd>Return a list of how many of various server things are used by a given client. <p>The client is identified by an $xid. It can be anything in the client's XID range and doesn't have to be currently allocated or created. For example to enquire about the current client use &quot;$X-&gt;{'resource_id_base'}&quot;.</p> <p>The return is a list of resource type (an atom integer) and count of those things,</p>  <pre>    ($atom, $count, $atom, $count, ...)
    </pre> <p>So for example to print all resources,</p>  <pre>    my @res = $X-&gt;XResourceQueryClientResources ($xid);
    while (@res) {
      my $type_atom = shift @res;
      my $count = shift @res;
      my $type_name = $X-&gt;atom_name($type_atom);
      printf &quot;type $type_name count $count\n&quot;;
    }
    </pre> <p>Or put the list into a hash to lookup a particular resource type,</p>  <pre>    my %res = $X-&gt;XResourceQueryClientResources ($xid);
    my $window_atom = X11::AtomConstants::WINDOW();
    my $windows = $res{$window_atom} || 0;
    my $grab_atom = $X-&gt;atom('PASSIVE GRAB');
    my $grabs = $res{$grab_atom} || 'no';
    print &quot;using $windows many windows, and $grabs passive grabs&quot;;
    </pre> <p>&quot;List::Pairwise&quot; has mapp() and other things to work with this sort of two-at-a-time list. See <i>examples/xresource-pairwise.pl</i> for a complete program.</p> <p>Generally a count entry is only present when the client has 1 or more of the thing. So if no pixmaps then no &quot;PIXMAP&quot; entry at all.</p> <p>Basics like &quot;WINDOW&quot;, &quot;PIXMAP&quot;, &quot;GC&quot; &quot;COLORMAP&quot;, &quot;FONT&quot; and &quot;CURSOR&quot; are how many of those in use. The server might also report things like &quot;PASSIVE GRAB&quot; or &quot;COLORMAP ENTRY&quot; (atoms with spaces in their names). The X.org server (circa version 1.9) even sometimes reports things like &quot;Unregistered resource 30&quot; (an atom with that name), which is something or other.</p> <p>If the given $xid is not a connected client then a &quot;BadValue&quot; error results. Be careful of that when querying resources of another client since the client might disconnect at any time. &quot;$X-&gt;robust_req()&quot; is good, or maybe &quot;GrabServer&quot; to hold connections between XResourceQueryClients() and XResourceQueryClientResources().</p> </dd> 
<dt>&quot;$bytes = $X-&gt;XResourceQueryClientPixmapBytes ($xid)&quot;</dt> 
<dd>Return the total bytes of memory on the server used by all the pixmaps of a given client. Pixmaps which only exist as window backgrounds or GC tiles or stipples are included, or should be. If the client has no pixmaps at all the return is 0. <p>The client is identified by an $xid as per XResourceQueryClientResources() above. It can be anything in the client's XID range, allocated or not.</p>  <pre>    my $pixmap = $X-&gt;new_rsrc;
    $X-&gt;CreatePixmap ($pixmap,
                      $X-&gt;{'root'},
                      $X-&gt;{'root_depth'},
                      100, 100);  # width,height
    my $xid = $X-&gt;{'resource_id_base'};  # own usage
    my $bytes = $X-&gt;XResourceQueryClientPixmapBytes ($xid);
    print &quot;total of all pixmaps is $bytes bytes of memory\n&quot;;
    </pre> <p>The return is a 64-bit value. On a 32-bit Perl a bigger than 32 bits is returned as floating point, or bigger than 53 bit float as &quot;Math::BigInt&quot;. Most of the time 32 bits is enough, since that would be 4 Gbytes of pixmaps, and or 53-bit float should be plenty, that being about 8192 terabytes!</p> <p>For reference, the X.org server circa version 1.11.4 had a bug where it didn't count space used by pixmaps of depth less than 8 (including depth 1 bitmaps) in the bytes returned.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::AtomConstants</p>
<p>X.org server source code &quot;http://cgit.freedesktop.org/xorg/xserver/tree/Xext/xres.c&quot;</p>
<p><b><a href="/docs/linux/man/1-xrestop/">xrestop</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
