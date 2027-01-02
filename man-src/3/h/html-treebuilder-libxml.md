---
title: "HTML::TreeBuilder::LibXML(3)"
name: "html-treebuilder-libxml"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-treebuilder-libxml/"
description: "HTML::TreeBuilder::LibXML – HTML::TreeBuilder and XPath compatible interface with libxml"
---

<p>HTML::TreeBuilder::LibXML – HTML::TreeBuilder and XPath compatible interface with libxml</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::TreeBuilder::LibXML;
    my $tree = HTML::TreeBuilder::LibXML-&gt;new;
    $tree-&gt;parse($html);
    $tree-&gt;eof;
    # $tree and $node compatible to HTML::Element
    my @nodes = $tree-&gt;findvalue($xpath);
    for my $node (@nodes) {
        print $node-&gt;tag;
        my %attr = $node-&gt;all_external_attr;
    }
    HTML::TreeBuilder::LibXML-&gt;replace_original(); # replace HTML::TreeBuilder::XPath-&gt;new</code></pre><h2>DESCRIPTION</h2>
<p>HTML::TreeBuilder::XPath is libxml based compatible interface to HTML::TreeBuilder, which could be slow for a large document.</p>
<p>HTML::TreeBuilder::LibXML is drop-in-replacement for HTML::TreeBuilder::XPath.</p>
<p>This module doesn't implement all of HTML::TreeBuilder and HTML::Element APIs, but enough methods are defined so modules like Web::Scraper work.</p> <h2>BENCHMARK</h2>
<p>This is a benchmark result by tools/benchmark.pl</p>

<pre>        Web::Scraper: 0.26
        HTML::TreeBuilder::XPath: 0.09
        HTML::TreeBuilder::LibXML: 0.01_01
                     Rate  no_libxml use_libxml
        no_libxml  5.45/s         --       -94%
        use_libxml 94.3/s      1632%         --
</pre> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
<p>Tatsuhiko Miyagawa &lt;miyagawa@cpan.org&gt;</p>
<p>Masahiro Chiba</p> <h2>THANKS TO</h2>
<p>woremacx++ http://d.hatena.ne.jp/woremacx/20080202/1201927162</p>
<p>id:dailyflower</p> <h2>SEE ALSO</h2>
<p>HTML::TreeBuilder, HTML::TreeBuilder::XPath</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
