---
title: "WWW::Search::Null::Error(3)"
name: "www-search-null-error"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-null-error/"
description: "WWW::Search::Null::Error – class for testing WWW::Search clients"
---

<p>WWW::Search::Null::Error – class for testing WWW::Search clients</p> <h2>SYNOPSIS</h2>
<pre><code>  require WWW::Search;
  my $oSearch = new WWW::Search('Null::Error');
  $oSearch-&gt;native_query('Makes no difference what you search for...');
  $oSearch-&gt;retrieve_some();
  my $oResponse = $oSearch-&gt;response;
  # You get an HTTP::Response object with a code of 500</code></pre><h2>DESCRIPTION</h2>
<p>This class is a specialization of WWW::Search that only returns an error message.</p>
<p>This module might be useful for testing a client program without actually being connected to any particular search engine.</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p>
