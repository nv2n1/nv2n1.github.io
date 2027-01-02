---
title: "Debian::Copyright::Stanza::OrSeparated(3)"
name: "debian-copyright-stanza-orseparated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-copyright-stanza-orseparated/"
description: "Debian::Copyright::Stanza::OrSeparated – 'or' separated field abstraction"
---

<p>Debian::Copyright::Stanza::OrSeparated – 'or' separated field abstraction</p> <h2>VERSION</h2>
<p>This document describes Debian::Copyright::Stanza::OrSeparated version 0.2 .</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = Debian::Copyright::Stanza::OrSeparated-&gt;new('Artistic');
    $f-&gt;add('GPL-1+ or BSD');
    print $f-&gt;as_string;
        # 'Artistic or GPL-1+ or BSD'
    print "$f";     # the same
    $f-&gt;sort;</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Copyright::Stanza::OrSeparated abstracts handling of the License fields in Files blocks, which are lists separated by 'or'. It also supports a body field representing the optional extended description of a License field.</p> <h2>CONSTRUCTOR</h2> <h3>new (initial values)</h3>
<p>The initial values list is parsed and may contain strings that are in fact 'or'-separated lists. These are split appropriately using Text::ParseWords' &quot;quotewords&quot; routine.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Returns text representation of the list. A simple join of the elements by &quot; or &quot;. The same function is used for overloading the stringification operation.</p> <h3>equals</h3>
<p>Natural implementation of the equality function.</p> <h3>add <i></i><i>@items</i><i></i></h3>
<p>Adds the given items to the list. Items that are already present are not added, keeping the list unique.</p> <h3>sort</h3>
<p>A handy method for sorting the list.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2011-12 Nicholas Bamber nicholas@periapt.co.uk</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
