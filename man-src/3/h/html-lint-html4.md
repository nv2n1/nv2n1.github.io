---
title: "HTML::Lint::HTML4(3)"
name: "html-lint-html4"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-lint-html4/"
description: "HTML::Lint::HTML4 – Rules for HTML 4 as used by HTML::Lint."
---

<p>HTML::Lint::HTML4 -- Rules for HTML 4 as used by HTML::Lint.</p> <h2>SYNOPSIS</h2>
<p>Collection of tags and attributes for use by HTML::Lint. You can add your own tags and attributes if you like.</p><pre><code>    # Add an attribute that your company uses.
    HTML::Lint::HTML4::add_attribute( 'body', 'proprietary-attribute' );
    # Add the HTML 5 &lt;canvas&gt; tag.
    HTML::Lint::HTML4::add_tag( 'canvas' );
    HTML::Lint::HTML4::add_attribute( 'canvas', $_ ) for qw( height width );</code></pre><p>This must be done before HTML::Lint does any validation. Note also that this modifies a global table, and is not on a per-object basis.</p><h2>FUNCTIONS</h2>
<p>The functions below are very specifically not exported, and need to be called with a complete package reference, so as to remind the programmer that she is monkeying with the entire package.</p> <h3>add_tag( $tag );</h3>
<p>Adds a tag to the list of tags that HTML::Lint knows about. If you specify a tag that HTML::Lint already knows about, then nothing is changed.</p>

<pre>    HTML::Lint::HTML4::add_tag( 'canvas' );
</pre> <h3>add_attribute( $tag, $attribute );</h3>
<p>Adds an attribute to a tag that HTML::Lint knows about. The tag must already be known to HTML::Lint or else this function will die.</p>

<pre>    HTML::Lint::HTML4::add_attribute( 'canvas', $_ ) for qw( height width );
</pre> <h2>AUTHOR</h2>
<p>Andy Lester &quot;andy at petdance.com&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2018 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>http://www.opensource.org/licenses/Artistic-2.0</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p>
