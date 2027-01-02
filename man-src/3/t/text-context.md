---
title: "Text::Context(3)"
name: "text-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-context/"
description: "Text::Context – Handle highlighting search result context snippets"
---

<p>Text::Context – Handle highlighting search result context snippets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Context;
  my $snippet = Text::Context-&gt;new($text, @keywords);
  $snippet-&gt;keywords("foo", "bar"); # In case you change your mind
  print $snippet-&gt;as_html;
  print $snippet-&gt;as_text;</code></pre><h2>DESCRIPTION</h2>
<p>Given a piece of text and some search terms, produces an object which locates the search terms in the message, extracts a reasonable-length string containing all the search terms, and optionally dumps the string out as HTML text with the search terms highlighted in bold.</p> <h3>new</h3>
<p>Creates a new snippet object for holding and formatting context for search terms.</p> <h3>keywords</h3>
<p>Accessor method to get/set keywords. As the context search is done case-insensitively, the keywords will be lower-cased.</p> <h3>paras</h3>
<pre>    @paras = $self-&gt;paras($maxlen)
</pre>
<p>Return shortened paragraphs to fit together into a snippet of at most $maxlen characters.</p> <h3>as_text</h3>
<p>Calculates a &quot;representative&quot; string which contains the given search terms. If there's lots and lots of context between the terms, it's replaced with an ellipsis.</p> <h3>as_html([ start =&gt; &quot;&lt;some tag&gt;&quot;, end =&gt; &quot;&lt;some end tag&gt;&quot; ])</h3>
<p>Markup the snippet as a HTML string using the specified delimiters or with a default set of delimiters (&quot;&lt;span class=&quot;quoted&quot;&gt;&quot;).</p> <h2>AUTHOR</h2>
<p>Original author: Simon Cozens</p>
<p>Current maintainer: Tony Bowden</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: <br/> bug-Text-Context@rt.cpan.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2002-2005 Kasei
  This program is free software; you can redistribute it and/or modify
  it under the terms of the GNU General Public License; either version
  2 of the License, or (at your option) any later version.
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
