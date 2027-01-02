---
title: "WWW::Search::Null::Count(3)"
name: "www-search-null-count"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-null-count/"
description: "WWW::Search::Null::Count – class for testing WWW::Search clients"
---

<p>WWW::Search::Null::Count – class for testing WWW::Search clients</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $iCount = 4;
  my $oSearch = new WWW::Search('Null::Count',
                                '_null_count' =&gt; $iCount,
                               );
  $oSearch-&gt;native_query('Makes no difference what you search for...');
  my @aoResults = $oSearch-&gt;results;
  # ...You get $iCount results.</code></pre><h2>DESCRIPTION</h2>
<p>This class is a specialization of WWW::Search that returns some hits, but no error message. The number of hits returned can be controlled by adding a '_null_count' hash entry onto the call to <b>WWW::Search::new()</b>. The default is 5.</p>
<p>This module might be useful for testing a client program without actually being connected to any particular search engine.</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p>
