---
title: "Filter::Template::UseBytes(3)"
name: "filter-template-usebytes"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-template-usebytes/"
description: "Filter::Template::UseBytes – conditionally use bytes.pm depending on availability"
---

<p>Filter::Template::UseBytes – conditionally use bytes.pm depending on availability</p> <h2>VERSION</h2>
<p>version 1.043</p> <h2>SYNOPSIS</h2>
<pre><code>        use Filter::Template ( isa =&gt; "Filter::Template::UseBytes" );
        print "Phi length in characters: ", length(chr(0x618)), "\n";
        {% use_bytes %}
        print "Phi length in bytes: ", length(chr(0x618)), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>The UseBytes template evaluates to &quot;use bytes;&quot; if Perl 5.005_55 or later is running. Otherwise it evaluates to an empty string, which does nothing but doesn't throw an exception either.</p> <h2>BUGS</h2>
<p>All the caveats of Filter::Template apply here.</p> <h2>SEE ALSO</h2>
<p>Filter::Template.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Filter::Template::UseBytes is Copyright 2000-2013 Rocco Caputo. All rights reserved. Filter::Template::UseBytes is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Filter::Template::UseBytes was previously known as POE::Macro::UseBytes.</p>
