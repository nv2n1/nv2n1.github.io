---
title: "Test::HTML::Content::NoXPath(3)"
name: "test-html-content-noxpath"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-html-content-noxpath/"
description: "Test::HTML::Content::NoXPath – HTML::TokeParser fallback for Test::HTML::Content"
---

<p>Test::HTML::Content::NoXPath – HTML::TokeParser fallback for Test::HTML::Content</p> <h2>SYNOPSIS</h2>
<pre><code>  # This module is implicitly loaded by Test::HTML::Content
  # if XML::XPath or HTML::Tidy::Simple are unavailable.</code></pre><h2>DESCRIPTION</h2>
<p>This is the module that gets loaded when Test::HTML::Content can't find its prerequisites :</p>

<pre>    XML::XPath
    HTML::Tidy
</pre> <h3>EXPORT</h3>
<p>Nothing. It stomps over the Test::HTML::Content namespace.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Max Maischein, corion@cpan.org</p> <h2>SEE ALSO</h2>
<p>Test::Builder,Test::Simple,HTML::TokeParser,Test::HTML::Lint,XML::XPath</p>
