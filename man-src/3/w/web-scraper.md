---
title: "Web::Scraper(3)"
name: "web-scraper"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-scraper/"
description: "Web::Scraper – Web Scraping Toolkit using HTML and CSS Selectors or XPath expressions"
---

<p>Web::Scraper – Web Scraping Toolkit using HTML and CSS Selectors or XPath expressions</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI;
  use Web::Scraper;
  use Encode;
  # First, create your scraper block
  my $authors = scraper {
      # Parse all TDs inside 'table[width="100%]"', store them into
      # an array 'authors'.  We embed other scrapers for each TD.
      process 'table[width="100%"] td', "authors[]" =&gt; scraper {
        # And, in each TD,
        # get the URI of "a" element
        process "a", uri =&gt; '@href';
        # get text inside "small" element
        process "small", fullname =&gt; 'TEXT';
      };
  };
  my $res = $authors-&gt;scrape( URI-&gt;new("http://search.cpan.org/author/?A") );
  # iterate the array 'authors'
  for my $author (@{$res-&gt;{authors}}) {
      # output is like:
      # Andy Adler      http://search.cpan.org/~aadler/
      # Aaron K Dancygier       http://search.cpan.org/~aakd/
      # Aamer Akhter    http://search.cpan.org/~aakhter/
      print Encode::encode("utf8", "$author-&gt;{fullname}\t$author-&gt;{uri}\n");
  }</code></pre><p>The structure would resemble this (visually) { authors =&gt; [ { fullname =&gt; $fullname, link =&gt; $uri }, { fullname =&gt; $fullname, link =&gt; $uri }, ] }</p><h2>DESCRIPTION</h2>
<p>Web::Scraper is a web scraper toolkit, inspired by Ruby's equivalent Scrapi. It provides a DSL-ish interface for traversing HTML documents and returning a neatly arranged Perl data structure.</p>
<p>The <i>scraper</i> and <i>process</i> blocks provide a method to define what segments of a document to extract. It understands HTML and CSS Selectors as well as XPath expressions.</p> <h2>METHODS</h2> <h3>scraper</h3>
<pre>  $scraper = scraper { ... };
</pre>
<p>Creates a new Web::Scraper object by wrapping the DSL code that will be fired when <i>scrape</i> method is called.</p> <h3>scrape</h3>
<pre>  $res = $scraper-&gt;scrape(URI-&gt;new($uri));
  $res = $scraper-&gt;scrape($html_content);
  $res = $scraper-&gt;scrape(\$html_content);
  $res = $scraper-&gt;scrape($http_response);
  $res = $scraper-&gt;scrape($html_element);
</pre>
<p>Retrieves the HTML from URI, HTTP::Response, HTML::Tree or text strings and creates a DOM object, then fires the callback scraper code to retrieve the data structure.</p>
<p>If you pass URI or HTTP::Response object, Web::Scraper will automatically guesses the encoding of the content by looking at Content-Type headers and META tags. Otherwise you need to decode the HTML to Unicode before passing it to <i>scrape</i> method.</p>
<p>You can optionally pass the base URL when you pass the HTML content as a string instead of URI or HTTP::Response.</p>

<pre>  $res = $scraper-&gt;scrape($html_content, &quot;http://example.com/foo&quot;);
</pre>
<p>This way Web::Scraper can resolve the relative links found in the document.</p> <h3>process</h3>
<pre>  scraper {
      process &quot;tag.class&quot;, key =&gt; 'TEXT';
      process '//tag[contains(@foo, &quot;bar&quot;)]', key2 =&gt; '@attr';
      process '//comment()', 'comments[]' =&gt; 'TEXT';
  };
</pre>
<p><i>process</i> is the method to find matching elements from HTML with CSS selector or XPath expression, then extract text or attributes into the result stash.</p>
<p>If the first argument begins with &quot;//&quot; or &quot;id(&quot; it's treated as an XPath expression and otherwise CSS selector.</p>

<pre>  # &lt;span class=&quot;date&quot;&gt;2008/12/21&lt;/span&gt;
  # date =&gt; &quot;2008/12/21&quot;
  process &quot;.date&quot;, date =&gt; 'TEXT';
  # &lt;div class=&quot;body&quot;&gt;&lt;a href=&quot;http://example.com/&quot;&gt;foo&lt;/a&gt;&lt;/div&gt;
  # link =&gt; URI-&gt;new(&quot;http://example.com/&quot;)
  process &quot;.body &gt; a&quot;, link =&gt; '@href';
  # &lt;div class=&quot;body&quot;&gt;&lt;!-- HTML Comment here --&gt;&lt;a href=&quot;http://example.com/&quot;&gt;foo&lt;/a&gt;&lt;/div&gt;
  # comment =&gt; &quot; HTML Comment here &quot;
  #
  # NOTES: A comment nodes are accessed when installed
  # the HTML::TreeBuilder::XPath (version &gt;= 0.14) and/or
  # the HTML::TreeBuilder::LibXML (version &gt;= 0.13)
  process &quot;//div[contains(@class, 'body')]/comment()&quot;, comment =&gt; 'TEXT';
  # &lt;div class=&quot;body&quot;&gt;&lt;a href=&quot;http://example.com/&quot;&gt;foo&lt;/a&gt;&lt;/div&gt;
  # link =&gt; URI-&gt;new(&quot;http://example.com/&quot;), text =&gt; &quot;foo&quot;
  process &quot;.body &gt; a&quot;, link =&gt; '@href', text =&gt; 'TEXT';
  # &lt;ul&gt;&lt;li&gt;foo&lt;/li&gt;&lt;li&gt;bar&lt;/li&gt;&lt;/ul&gt;
  # list =&gt; [ &quot;foo&quot;, &quot;bar&quot; ]
  process &quot;li&quot;, &quot;list[]&quot; =&gt; &quot;TEXT&quot;;
  # &lt;ul&gt;&lt;li id=&quot;1&quot;&gt;foo&lt;/li&gt;&lt;li id=&quot;2&quot;&gt;bar&lt;/li&gt;&lt;/ul&gt;
  # list =&gt; [ { id =&gt; &quot;1&quot;, text =&gt; &quot;foo&quot; }, { id =&gt; &quot;2&quot;, text =&gt; &quot;bar&quot; } ];
  process &quot;li&quot;, &quot;list[]&quot; =&gt; { id =&gt; '@id', text =&gt; &quot;TEXT&quot; };
</pre> <h3>process_first</h3>
<p>&quot;process_first&quot; is the same as &quot;process&quot; but stops when the first matching result is found.</p>

<pre>  # &lt;span class=&quot;date&quot;&gt;2008/12/21&lt;/span&gt;
  # &lt;span class=&quot;date&quot;&gt;2008/12/22&lt;/span&gt;
  # date =&gt; &quot;2008/12/21&quot;
  process_first &quot;.date&quot;, date =&gt; 'TEXT';
</pre> <h3>result</h3>
<p>&quot;result&quot; allows one to return not the default value after processing but a single value specified by a key or a hash reference built from several keys.</p>

<pre>  process 'a', 'want[]' =&gt; 'TEXT';
  result 'want';
</pre> <h2>EXAMPLES</h2>
<p>There are many examples in the &quot;eg/&quot; dir packaged in this distribution. It is recommended to look through these.</p> <h2>NESTED SCRAPERS</h2>
<p>Scrapers can be nested thus allowing to scrape already captured data.</p>

<pre>  # &lt;ul&gt;
  # &lt;li class=&quot;foo&quot;&gt;&lt;a href=&quot;foo1&quot;&gt;bar1&lt;/a&gt;&lt;/li&gt;
  # &lt;li class=&quot;bar&quot;&gt;&lt;a href=&quot;foo2&quot;&gt;bar2&lt;/a&gt;&lt;/li&gt;
  # &lt;li class=&quot;foo&quot;&gt;&lt;a href=&quot;foo3&quot;&gt;bar3&lt;/a&gt;&lt;/li&gt;
  # &lt;/ul&gt;
  # friends =&gt; [ {href =&gt; 'foo1'}, {href =&gt; 'foo2'} ];
  process 'li', 'friends[]' =&gt; scraper {
    process 'a', href =&gt; '@href',
  };
</pre> <h2>FILTERS</h2>
<p>Filters are applied to the result after processing. They can be declared as anonymous subroutines or as class names.</p>

<pre>  process $exp, $key =&gt; [ 'TEXT', sub { s/foo/bar/ } ];
  process $exp, $key =&gt; [ 'TEXT', 'Something' ];
  process $exp, $key =&gt; [ 'TEXT', '+MyApp::Filter::Foo' ];
</pre>
<p>Filters can be stacked</p>

<pre>  process $exp, $key =&gt; [ '@href', 'Foo', '+MyApp::Filter::Bar', \&amp;baz ];
</pre>
<p>More about filters you can find in Web::Scraper::Filter documentation.</p> <h2>XML backends</h2>
<p>By default HTML::TreeBuilder::XPath is used, this can be replaces by a XML::LibXML backend using Web::Scraper::LibXML module.</p>

<pre>  use Web::Scraper::LibXML;
  # same as Web::Scraper
  my $scraper = scraper { ... };
</pre> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://blog.labnotes.org/category/scrapi/&gt;</p>
<p>HTML::TreeBuilder::XPath</p>
