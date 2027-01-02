---
title: "WWW::Search::Googlism(3)"
name: "www-search-googlism"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-googlism/"
description: "WWW::Search::Googlism – Searching Googlism"
---

<p>WWW::Search::Googlism – Searching Googlism</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search::Googlism;
  $query = "googlism";
  $search = new WWW::Search('Googlism');
  $search-&gt;native_query(WWW::Search::escape_query($query), { type =&gt; 'who' });
  while (my $result = $search-&gt;next_result()) {
      print "$result\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Search::Googlism is a subclass of WWW::Search. Users can use this module to search http://www.googlism.com/.</p>
<p>See also &quot;googlism.pl&quot; in bin distributed with this module.</p> <h2>TYPES</h2>
<p>Four types of searching Googlism are &quot;who is&quot;, &quot;what is&quot;, &quot;where is&quot;, and &quot;when is&quot;. Specify it with parameter 'type'.</p> <h2>AUTHOR</h2>
<p>xern &lt;xern@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Released under The Artistic License</p> <h2>SEE ALSO</h2>
<p>WWW::Search, &quot;googlism.pl&quot; in bin</p>
