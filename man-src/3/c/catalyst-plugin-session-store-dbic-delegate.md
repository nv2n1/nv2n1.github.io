---
title: "Catalyst::Plugin::Session::Store::DBIC::Delegate(3)"
name: "catalyst-plugin-session-store-dbic-delegate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-store-dbic-delegate/"
description: "Catalyst::Plugin::Session::Store::DBIC::Delegate – Delegates between the session and flash rows"
---

<p>Catalyst::Plugin::Session::Store::DBIC::Delegate – Delegates between the session and flash rows</p> <h2>DESCRIPTION</h2>
<p>This class delegates between two rows in your sessions table for a given session (session and flash). This is done for compatibility with Catalyst::Plugin::Session::Store::DBI.</p> <h2>METHODS</h2> <h3>session</h3>
<p>Return the session row for this delegate.</p> <h3>flash</h3>
<p>Return the flash row for this delegate.</p> <h3>_load_row</h3>
<p>Load the specified session or flash row from the database. This is a wrapper around &quot;find_or_create&quot; in DBIx::Class::ResultSet to add support for transactions.</p> <h3>expires</h3>
<p>Return the expires row for this delegate. As with Catalyst::Plugin::Session::Store::DBI, this maps to the &quot;session&quot; row.</p> <h3>flush</h3>
<p>Update the session and flash data in the backend store.</p> <h3>_clear_instance_data</h3>
<p>Remove any references held by the delegate.</p> <h2>AUTHOR</h2>
<p>Daniel Westermann-Clark &lt;danieltwc@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2008 Daniel Westermann-Clark, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
