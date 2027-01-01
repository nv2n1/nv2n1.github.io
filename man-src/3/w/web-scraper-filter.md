---
title: "Web::Scraper::Filter(3)"
name: "web-scraper-filter"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-scraper-filter/"
description: "Web::Scraper::Filter – Base class for Web::Scraper filters"
---

<p>Web::Scraper::Filter – Base class for Web::Scraper filters</p> <h2>SYNOPSIS</h2>
<pre><code>  package Web::Scraper::Filter::YAML;
  use base qw( Web::Scraper::Filter );
  use YAML ();
  sub filter {
      my($self, $value) = @_;
      YAML::Load($value);
  }
  1;
  use Web::Scraper;
  my $scraper = scraper {
      process ".yaml-code", data =&gt; [ 'TEXT', 'YAML' ];
  };</code></pre><h2>DESCRIPTION</h2>
<p>Web::Scraper::Filter is a base class for text filters in Web::Scraper. You can create your own text filter by subclassing this module.</p>
<p>There are two ways to create and use your custom filter. If you name your filter Web::Scraper::Filter::Something, you just call:</p>

<pre>  process $exp, $key =&gt; [ 'TEXT', 'Something' ];
</pre>
<p>If you declare your filter under your own namespace, like 'MyApp::Filter::Foo',</p>

<pre>  process $exp, $key =&gt; [ 'TEXT', '+MyApp::Filter::Foo' ];
</pre>
<p>You can also inline your filter function or regexp without creating a filter class:</p>

<pre>  process $exp, $key =&gt; [ 'TEXT', sub { s/foo/bar/ } ];
  process $exp, $key =&gt; [ 'TEXT', qr/Price: (\d+)/ ];
  process $exp, $key =&gt; [ 'TEXT', qr/(?&lt;name&gt;\w+): (?&lt;value&gt;\w+)/ ];
</pre>
<p>Note that this function munges $_ and returns the count of replacement. Filter code special cases if the return value of the callback is number and $_ value is updated.</p>
<p>You can, of course, stack filters like:</p>

<pre>  process $exp, $key =&gt; [ '@href', 'Foo', '+MyApp::Filter::Bar', \&amp;baz ];
</pre> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
