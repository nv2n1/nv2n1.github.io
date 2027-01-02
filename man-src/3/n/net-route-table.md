---
title: "Net::Route::Table(3)"
name: "net-route-table"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-route-table/"
description: "Net::Route::Table – A routing table, such as your system's."
---

<p>Net::Route::Table – A routing table, such as your system's.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Route::Table;
    $table_ref = Net::Route::Table-&gt;from_system();
    my $default_route_ref = $table_ref-&gt;default_route();
    my $routes_ref = $table_ref-&gt;all_routes();</code></pre><h2>VERSION</h2>
<p>Revision $Revision: 363 $.</p> <h2>DESCRIPTION</h2>
<p>This class represents a routing table. It can be read from the system and gives access to appropriate selections of routes.</p> <h2>INTERFACE</h2> <h3>Class Methods</h3>
<p><i></i><b><i>from_system()</i></b><i></i></p>
<p>Returns the system's routing table as a Net::Route::Table object.</p> <h3>Object Methods</h3> <h3><b>default_route()</b></h3>
<p>Returns the current default route of the system as a Net::Route object.</p> <h3><b>all_routes()</b></h3>
<p>Returns the complete routing table as an arrayref of Net::Route objects. The active routes are listed first, then the results are sorted by increasing metric.</p> <h2>AUTHOR</h2>
<p>Created by Alexandre Storoz, &quot;&lt;astoroz@straton-it.fr&gt;&quot;</p>
<p>Maintained by Thomas Equeter, &quot;&lt;tequeter@straton-it.fr&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2009 Straton IT.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
