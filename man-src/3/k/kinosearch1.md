---
title: "KinoSearch1(3)"
name: "kinosearch1"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1/"
description: "KinoSearch1 – search engine library"
---

<p>KinoSearch1 – search engine library</p> <h2>VERSION</h2>
<p>1.01</p> <h2>STABLE FORK</h2>
<p>KinoSearch1 is a fork of KinoSearch version 0.165 intended to provide stability and backwards compatibility. For the latest features, see the main branch.</p> <h2>SYNOPSIS</h2>
<p>First, write an application to build an inverted index, or "invindex", from your document collection.</p><pre><code>    use KinoSearch1::InvIndexer;
    use KinoSearch1::Analysis::PolyAnalyzer;
    
    my $analyzer
        = KinoSearch1::Analysis::PolyAnalyzer-&gt;new( language =&gt; 'en' );
    
    my $invindexer = KinoSearch1::InvIndexer-&gt;new(
        invindex =&gt; '/path/to/invindex',
        create   =&gt; 1,
        analyzer =&gt; $analyzer,
    );
    
    $invindexer-&gt;spec_field( 
        name  =&gt; 'title',
        boost =&gt; 3,
    );
    $invindexer-&gt;spec_field( name =&gt; 'bodytext' );
    
    while ( my ( $title, $bodytext ) = each %source_documents ) {
        my $doc = $invindexer-&gt;new_doc;
    
        $doc-&gt;set_value( title    =&gt; $title );
        $doc-&gt;set_value( bodytext =&gt; $bodytext );
    
        $invindexer-&gt;add_doc($doc);
    }
    
    $invindexer-&gt;finish;</code></pre><p>Then, write a second application to search the invindex:</p><pre><code>    use KinoSearch1::Searcher;
    use KinoSearch1::Analysis::PolyAnalyzer;
    
    my $analyzer
        = KinoSearch1::Analysis::PolyAnalyzer-&gt;new( language =&gt; 'en' );
    
    my $searcher = KinoSearch1::Searcher-&gt;new(
        invindex =&gt; '/path/to/invindex',
        analyzer =&gt; $analyzer,
    );
    
    my $hits = $searcher-&gt;search( query =&gt; "foo bar" );
    while ( my $hit = $hits-&gt;fetch_hit_hashref ) {
        print "$hit-&gt;{title}\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>KinoSearch1 is a loose port of the Java search engine library Apache Lucene, written in Perl and C. The archetypal application is website search, but it can be put to many different uses.</p> <h3>Features</h3>
<ul> <li>Extremely fast and scalable - can handle millions of documents</li> <li>Incremental indexing (addition/deletion of documents to/from an existing index).</li> <li>Full support for 12 Indo-European languages.</li> <li>Support for boolean operators AND, OR, and AND NOT; parenthetical groupings, and prepended +plus and -minus</li> <li>Algorithmic selection of relevant excerpts and highlighting of search terms within excerpts</li> <li>Highly customizable query and indexing APIs</li> <li>Phrase matching</li> <li>Stemming</li> <li>Stoplists</li>
</ul> <h3>Getting Started</h3>
<p>KinoSearch1 has many, many classes, but you only need to get acquainted with three to start with:</p>
<ul> <li>KinoSearch1::InvIndexer</li> <li>KinoSearch1::Searcher</li> <li>KinoSearch1::Analysis::PolyAnalyzer</li>
</ul>
<p>Probably the quickest way to get something up and running is to cut and paste the sample applications out of KinoSearch1::Docs::Tutorial and adapt them for your purposes.</p> <h2>SEE ALSO</h2>
<p>The actively developed main branch, KinoSearch.</p>
<p>The KinoSearch homepage, where you'll find links to the mailing list and so on, is &lt;http://www.rectangular.com/kinosearch&gt;.</p>
<p>The Lucene homepage is &lt;http://lucene.apache.org&gt;.</p>
<p>KinoSearch1::Docs::FileFormat, for an overview of the invindex file format.</p> <h2>History</h2>
<p>Search::Kinosearch 0.02x, no longer supported, is this suite's forerunner. Plucene is a pure-Perl port of Lucene 1.3. KinoSearch is a from-scratch project which attempts to draws on the lessons of both. The API is not compatible with either.</p>
<p>KinoSearch is named for Kino, the main character in John Steinbeck's novella, &quot;The Pearl&quot;.</p> <h2>SUPPORT</h2>
<p>Please direct support questions to the KinoSearch mailing list: subscription information at &lt;http://www.rectangular.com/kinosearch&gt;.</p> <h2>BUGS</h2>
<p>UTF-8 scalars are not indexed properly. This is fixed in KinoSearch 0.3x, but cannot be fixed in KinoSearch1 without breaking index compatibility with KinoSearch 0.165 from which KinoSearch1 was forked.</p>
<p>Not thread-safe.</p>
<p>Indexing crashes reliably on Solaris 2.9 or other systems which are fussy about pointer alignment.</p>
<p>Please report any other bugs or feature requests to &quot;bug-kinosearch1@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=KinoSearch1&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Terms of usage for Apache Lucene, from which portions of KinoSearch1 are derived, are spelled out in the Apache License: see the file &quot;ApacheLicense2.0.txt&quot;.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
