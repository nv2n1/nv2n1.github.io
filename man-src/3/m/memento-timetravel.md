---
title: "Memento::TimeTravel(3)"
name: "memento-timetravel"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memento-timetravel/"
description: "Memento::TimeTravel – A time traveler for URLS"
---

<p>Memento::TimeTravel – A time traveler for URLS</p> <h2>SYNOPSIS</h2>
<pre><code>  use Memento::TimeTravel;
  my $traveler = Memento::TimeTravel-&gt;new();
  my $mementos = $traveler-&gt;find_mementos('http://www.ugent.be/',2013);</code></pre><h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
