---
title: "Net::Hotline::TrackerListItem(3)"
name: "net-hotline-trackerlistitem"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hotline-trackerlistitem/"
description: "Net::Hotline::TrackerListItem – File object used internally by Net::Hotline::Client"
---

<p>Net::Hotline::TrackerListItem – File object used internally by Net::Hotline::Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Hotline::TrackerListItem;
    $file = new Net::Hotline::TrackerListItem;
    $file-&gt;address("hotline.foo.com");
    $file-&gt;port(5500);
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Net::Hotline::TrackerListItem is a simple class for storing and retrieving tracked server information, You should never have to create your own Net::Hotline::TrackerListItem objects when using Net::Hotline::Client. Getting and (to a lesser extent) setting attributes is all that should be necessary.</p> <h2>CONSTRUCTION</h2>
<dl> 
<dt>new ADDRESS, PORT, NUM_USERS, NAME, DESCRIPTION</dt> 
<dd>With exactly five arguments, creates a new Net::Hotline::TrackerListItem object with all attributes set. With no arguments, creates a new Net::Hotline::TrackerListItem object with all attributes set to undef.</dd>
</dl> <h2>METHODS</h2>
<p>All the Net::Hotline::TrackerListItem methods are simple attribute get/set routines. If given an argument, they set an attribute. In all cases, they return the current value of the attribute.</p>
<dl> 
<dt>address TEXT</dt> 
<dd>The IP address of the server.</dd> 
<dt>port NUM</dt> 
<dd>The port the server is running on.</dd> 
<dt>num_users NUM</dt> 
<dd>The (claimed) number of users connected to the server.</dd> 
<dt>name TEXT</dt> 
<dd>The server name, as set by the server administrator (i.e. &quot;Ambrosia Software&quot; or &quot;Myth Central&quot;)</dd> 
<dt>description TEXT</dt> 
<dd>The server description, as set by the server administrator.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@mindspring.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1999 by John Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
