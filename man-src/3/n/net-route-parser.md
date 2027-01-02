---
title: "Net::Route::Parser(3)"
name: "net-route-parser"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-route-parser/"
description: "Net::Route::Parser – Internal class"
---

<p>Net::Route::Parser – Internal class</p> <h2>SYNOPSIS</h2>
<pre><code>Not used directly.</code></pre><h2>VERSION</h2>
<p>Revision $Revision: 363 $.</p> <h2>DESCRIPTION</h2>
<p>This is a base class for the system-specific parsers. It is not usable directly (abstract).</p>
<p>System-specific parsers should inherit from this class to obtain common functionality.</p> <h2>INTERFACE</h2>
<p>This interface is subject to change until version 1.</p> <h3>Object Methods</h3>
<p><i></i><b><i>from_system()</i></b><i></i></p>
<p>Implementation of &quot;Net::Route::Table::from_system()&quot;.</p>
<p><i></i><b><i>command_line()</i></b><i> [pure virtual]</i></p>
<p>What you want to read the information from, as either:</p>
<ul> <li>a string - it will undergo shell expansion</li> <li>an arrayref - the command and its arguments, without shell expansion</li>
</ul>
<p>Implement this in subclasses.</p>
<p><i>parse_routes( </i><i>$text_lines_ref</i><i> ) [pure virtual]</i></p>
<p>Reads and parses the routes from the output of the command, returns an arrayref of Net::Route objects.</p>
<p><i>create_ip_object ( </i><i>$address</i><i>, </i><i>$mask</i><i> )</i></p>
<p>Factory of NetAddr::IP objects for centralized error management. Dies if the arguments do not constitute a valid IP or network address.</p> <h2>AUTHOR</h2>
<p>Created by Alexandre Storoz, &quot;&lt;astoroz@straton-it.fr&gt;&quot;</p>
<p>Maintained by Thomas Equeter, &quot;&lt;tequeter@straton-it.fr&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2009 Straton IT.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
