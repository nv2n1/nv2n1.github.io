---
title: "Plucene(3)"
name: "plucene"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene/"
description: "Plucene – A Perl port of the Lucene search engine"
---

<p>Plucene – A Perl port of the Lucene search engine</p> <h2>SYNOPSIS</h2>
<h3>Create Documents by adding Fields:</h3><pre><code>        my $doc = Plucene::Document-&gt;new;
        $doc-&gt;add(Plucene::Document::Field-&gt;Text(content =&gt; $content));
        $doc-&gt;add(Plucene::Document::Field-&gt;Text(author =&gt; "Your Name"));</code></pre><h3>Choose Your Analyser and add documents to an Index Writer</h3><pre><code>        my $analyzer = Plucene::Analysis::SimpleAnalyzer-&gt;new();
        my $writer = Plucene::Index::Writer-&gt;new("my_index", $analyzer, 1);
        $writer-&gt;add_document($doc);
        undef $writer; # close</code></pre><p>Search by building a Query</p><pre><code>        my $parser = Plucene::QueryParser-&gt;new({
                analyzer =&gt; Plucene::Analysis::SimpleAnalyzer-&gt;new(),
                default  =&gt; "text" # Default field for non-specified queries
        });
        my $query = $parser-&gt;parse('author:"Your Name"');</code></pre><p>Then pass the Query to an IndexSearcher and collect hits</p><pre><code>        my $searcher = Plucene::Search::IndexSearcher-&gt;new("my_index");
        my @docs;
        my $hc = Plucene::Search::HitCollector-&gt;new(collect =&gt; sub {
                my ($self, $doc, $score) = @_;
                push @docs, $searcher-&gt;doc($doc);
        });
        $searcher-&gt;search_hc($query =&gt; $hc);</code></pre><h2>DESCRIPTION</h2>
<p>Plucene is a fully-featured and highly customizable search engine toolkit based on the Lucene API. (&lt;http://jakarta.apache.org/lucene&gt;)</p>
<p>It is not, in and of itself, a functional search engine - you are expected to subclass and tie all the pieces together to suit your own needs. The synopsis above gives a rough indication of how to use the engine in simple cases. See Plucene::Simple for one example of tying it all together.</p>
<p>The tests shipped with Plucene provide a variety of other examples of how use this.</p> <h2>EXTENSIONS</h2>
<p>Plucene comes shipped with some default Analyzers. However it is expected that users will want to create Analyzers to meet their own needs. To avoid namespace corruption, anyone releasing such Analyzers to CPAN (which is encouraged!) should place them in the namespace Plucene::Plugin::Analyzer::.</p> <h2>DOCUMENTATION</h2>
<p>Although most of the Perl modules should be well documented, the Perl API mirrors Lucene's to such an extent that reading Lucene's documentation will give you a good idea of how to do more advanced stuff with Plucene. See particularly the ONJava articles &lt;http://www.onjava.com/pub/a/onjava/2003/01/15/lucene.html&gt; and &lt;http://www.onjava.com/pub/a/onjava/2003/03/05/lucene.html&gt;. These are brilliant introductions to the concepts surrounding Lucene, how it works, and how to extend it.</p> <h2>COMPATIBILITY</h2>
<p>For the most part Lucene and Plucene indexes are created in the same manner. However, due to current implementation details, the indexes will generally not be compatible. It should theoretically be possible to convert index files in either direction between Plucene and Lucene, but no tools are currently provided to do so.</p>
<p>As Plucene is still undergoing development, we cannot guarantee index format compatibility across releases. If you're using Plucene in production code, you need to ensure that you can recreate the indexes.</p> <h2>MISSING FEATURES</h2>
<p>The following features have not yet been fully implemented:</p>
<ul> <li>Wildcard searches</li> <li>Range searches</li>
</ul> <h2>MAILING LIST</h2>
<p>Bug reports, patches, queries, discussion etc should be addressed to the mailing list. More information on the list can be found at:</p>
<p>&lt;http://www.kasei.com/mailman/listinfo/plucene&gt;</p> <h2>AUTHORS</h2>
<p>Initially ported by Simon Cozens and Marc Kerr.</p>
<p>Currently maintained by Tony Bowden and Marty Pauley.</p>
<p>Original Java Lucene by Doug Cutting and others.</p> <h2>THANKS</h2>
<p>The initial development and ongoing maintenance of Plucene has been funded and supported by Kasei &lt;http://www.kasei.com/&gt;</p> <h2>LICENSE</h2>
<p>This software is licensed under the same terms as Perl itself.</p>
