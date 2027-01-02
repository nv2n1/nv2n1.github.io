---
title: "Pandoc::Filter::Multifilter(3)"
name: "pandoc-filter-multifilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-filter-multifilter/"
description: "Pandoc::Filter::Multifilter – apply filters from metadata field \"multifilter\""
---

<p>Pandoc::Filter::Multifilter – apply filters from metadata field &quot;multifilter&quot;</p> <h2>DESCRIPTION</h2>
<p>This filter is provided as system-wide executable multifilter, see there for additional documentation.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new multifilter.</p> <h3>apply( $doc [, $format [, $metadata ] ] )</h3>
<p>Apply all filters specified in document metadata field &quot;metafilters&quot;.</p> <h2>FUNCTIONS</h2> <h3>find_filter( $name [, $DATADIR ] )</h3>
<p>Find a filter by its name in &quot;$DATADIR/filters&quot;, where $DATADIR is the user data directory (&quot;.pandoc&quot; in ~ or %appdata%\pandoc), and in $PATH. Returns a list of command line arguments to execute the filter or throw an exception.</p> <h3>apply_filter( $doc, $format, @filter )</h3>
<p>Apply a filter, given by its command line arguments, to a Pandoc Document element and return a transformed Document or throw an exception on error. Can be called like this:</p>

<pre>  apply_filter( $doc, $format, find_filter( $name ) );
</pre>
