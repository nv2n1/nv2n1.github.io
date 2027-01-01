---
title: "String::Copyright(3)"
name: "string-copyright"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-copyright/"
description: "String::Copyright – Representation of text-based copyright statements"
---

<p>String::Copyright – Representation of text-based copyright statements</p> <h2>VERSION</h2>
<p>Version 0.003014</p> <h2>SYNOPSIS</h2>
<pre><code>    use String::Copyright;
    my $copyright = copyright(&lt;&lt;'END');
    copr. © 1999,2000 Foo Barbaz &lt;fb@acme.corp&gt; and Acme Corp.
    Copyright (c) 2001,2004 Foo (work address) &lt;foo@zorg.corp&gt;
    Copyright 2003, Foo B. and friends
    © 2000, 2002 Foo Barbaz &lt;foo@bar.baz&gt;
    END
    print $copyright;
    # Copyright 1999-2000 Foo Barbaz &lt;fb@acme.com&gt; and Acme Corp.
    # Copyright 2000, 2002 Foo Barbaz and Acme Corp.
    # Copyright 2001, 2004 Foo (work address) &lt;foo@zorg.org&gt;
    # Copyright 2003 Foo B. and friends</code></pre><h2>DESCRIPTION</h2>
<p>String::Copyright identifies copyright statements in a string and serializes them in a normalized format.</p> <h2>OPTIONS</h2>
<p>Options can be set as an argument to the 'use' statement.</p> <h3>threshold, threshold_before, threshold_after</h3>
<pre>    use String::Copyright { threshold_after =&gt; 5 };
</pre>
<p>Stop parsing after this many lines without copyright information, before or after having found any copyright information at all. &quot;threshold&quot; sets both &quot;threshold_before&quot; and &quot;threshold_after&quot;.</p>
<p>By default unset: All lines are parsed.</p> <h3>format( \&amp;sub )</h3>
<pre>    use String::Copyright { format =&gt; \&amp;GNU_style } };
    sub GNU_style {
        my ( $years, $owners ) = @_;
        return 'Copyright (C) ' . join '  ', $years || '', $owners || '';
    }
</pre> <h2>FUNCTIONS</h2>
<p>Exports one function: &quot;copyright&quot;. This module uses Exporter::Tiny to export functions, which allows for flexible import options; see the Exporter::Tiny documentation for details.</p> <h2>SEE ALSO</h2>
<ul> <li>Encode</li> <li>Exporter::Tiny</li>
</ul> <h2>BUGS/CAVEATS/etc</h2>
<p>String::Copyright operates on strings, not bytes. Data encoded as UTF-8, Latin1 or other formats need to be decoded to strings before use.</p>
<p>Only ASCII characters and <b>©</b> (copyright sign) are directly processed.</p>
<p>If copyright sign is not detected or accents or multi-byte characters display wrong, then most likely the data was not decoded into a string.</p>
<p>If ranges or lists of years are not tidied, then maybe it contained non-ASCII whitespace or digits.</p> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This program is based on the script &quot;licensecheck&quot; from the KDE SDK, originally introduced by Stefan Westerfeld &quot;&lt;stefan@space.twc.de&gt;&quot;.</p>

<pre>  Copyright © 2007, 2008 Adam D. Barratt
  Copyright © 2005-2012, 2016, 2018, 2020-2021 Jonas Smedegaard
  Copyright © 2018, 2020-2021 Purism SPC
</pre>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
