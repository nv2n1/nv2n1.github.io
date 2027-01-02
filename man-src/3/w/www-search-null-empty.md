---
title: "WWW::Search::Null::Empty(3)"
name: "www-search-null-empty"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-null-empty/"
description: "WWW::Search::Null::Empty – class for testing WWW::Search clients"
---

<p>WWW::Search::Null::Empty – class for testing WWW::Search clients</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $oSearch = new WWW::Search('Null::Empty');
  $oSearch-&gt;native_query('Makes no difference what you search for...');
  my @aoResults = $oSearch-&gt;results;
  # You get no results...
  my $oResponse = $oSearch-&gt;response;
  # ...But you get an HTTP::Response object with a code of 200</code></pre><h2>DESCRIPTION</h2>
<p>This class is a specialization of WWW::Search that returns no hits, but no error message.</p>
<p>This module might be useful for testing a client program without actually being connected to any particular search engine.</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p>
